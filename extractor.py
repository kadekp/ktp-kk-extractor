import os
import base64
import requests
import json
from pathlib import Path
from PIL import Image
from io import BytesIO
from typing import Dict, List, Optional
from prompts import get_ktp_prompt, get_kk_prompt, KTP_FIELDS, KK_FIELDS, KK_MEMBER_FIELDS

class IDCardExtractor:
    def __init__(self, api_key: str, model: str = "opengvlab/internvl3-78b"):
        self.api_key = api_key
        self.model = model
        self.api_url = "https://openrouter.ai/api/v1/chat/completions"
        
    def encode_image(self, image_path: str) -> str:
        """Encode image to base64 string."""
        try:
            with Image.open(image_path) as img:
                if img.mode != 'RGB':
                    img = img.convert('RGB')
                
                buffered = BytesIO()
                img.save(buffered, format="JPEG", quality=95)
                img_str = base64.b64encode(buffered.getvalue()).decode()
                return f"data:image/jpeg;base64,{img_str}"
        except Exception as e:
            raise Exception(f"Error encoding image: {str(e)}")
    
    def call_vlm(self, image_base64: str, prompt: str) -> str:
        """Call the VLM API with the image and prompt."""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/ktp-kk-extractor",
            "X-Title": "KTP/KK Extractor"
        }
        
        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": prompt
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": image_base64
                            }
                        }
                    ]
                }
            ],
            "temperature": 0.1,
            "max_tokens": 2000
        }
        
        try:
            response = requests.post(self.api_url, headers=headers, json=payload)
            response.raise_for_status()
            result = response.json()
            return result['choices'][0]['message']['content']
        except requests.exceptions.RequestException as e:
            raise Exception(f"API request failed: {str(e)}")
        except (KeyError, IndexError) as e:
            raise Exception(f"Unexpected API response format: {str(e)}")
    
    def parse_ktp_response(self, response: str) -> Dict[str, str]:
        """Parse KTP extraction response into dictionary."""
        result = {}
        lines = response.strip().split('\n')
        
        for line in lines:
            if ':' in line:
                key_value = line.split(':', 1)
                if len(key_value) == 2:
                    key = key_value[0].strip().lower().replace(' ', '_')
                    value = key_value[1].strip()
                    if key in KTP_FIELDS:
                        result[key] = value if value != "-" else ""
        
        for field in KTP_FIELDS:
            if field not in result:
                result[field] = ""
                
        return result
    
    def parse_kk_response(self, response: str) -> Dict:
        """Parse KK extraction response into dictionary."""
        result = {
            "header": {},
            "members": []
        }
        
        lines = response.strip().split('\n')
        current_member = None
        member_data = {}
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            if line.startswith('MEMBER_'):
                if member_data:
                    result["members"].append(member_data)
                member_data = {}
                current_member = True
                continue
            
            if ':' in line:
                key_value = line.split(':', 1)
                if len(key_value) == 2:
                    key = key_value[0].strip().lower().replace(' ', '_')
                    value = key_value[1].strip()
                    
                    if current_member:
                        if key in KK_MEMBER_FIELDS:
                            member_data[key] = value if value != "-" else ""
                    else:
                        if key in KK_FIELDS:
                            result["header"][key] = value if value != "-" else ""
        
        if member_data:
            result["members"].append(member_data)
        
        for field in KK_FIELDS:
            if field not in result["header"]:
                result["header"][field] = ""
                
        return result
    
    def extract_ktp(self, image_path: str) -> Dict[str, str]:
        """Extract information from KTP image."""
        image_base64 = self.encode_image(image_path)
        prompt = get_ktp_prompt()
        response = self.call_vlm(image_base64, prompt)
        return self.parse_ktp_response(response)
    
    def extract_kk(self, image_path: str) -> Dict:
        """Extract information from KK image."""
        image_base64 = self.encode_image(image_path)
        prompt = get_kk_prompt()
        response = self.call_vlm(image_base64, prompt)
        return self.parse_kk_response(response)
    
    def format_ktp_csv(self, data: Dict[str, str]) -> str:
        """Format KTP data as CSV."""
        headers = []
        values = []
        
        for field in KTP_FIELDS:
            headers.append(field.upper())
            values.append(data.get(field, ""))
        
        csv_header = ",".join(headers)
        csv_values = ",".join([f'"{v}"' if ',' in v else v for v in values])
        
        return f"{csv_header}\n{csv_values}"
    
    def format_kk_csv(self, data: Dict) -> str:
        """Format KK data as CSV."""
        result = []
        
        result.append("=== HEADER INFORMATION ===")
        headers = []
        values = []
        for field in KK_FIELDS:
            headers.append(field.upper())
            values.append(data["header"].get(field, ""))
        
        csv_header = ",".join(headers)
        csv_values = ",".join([f'"{v}"' if ',' in v else v for v in values])
        result.append(csv_header)
        result.append(csv_values)
        
        if data["members"]:
            result.append("\n=== FAMILY MEMBERS ===")
            member_headers = []
            for field in KK_MEMBER_FIELDS:
                member_headers.append(field.upper())
            result.append(",".join(member_headers))
            
            for member in data["members"]:
                member_values = []
                for field in KK_MEMBER_FIELDS:
                    value = member.get(field, "")
                    member_values.append(f'"{value}"' if ',' in value else value)
                result.append(",".join(member_values))
        
        return "\n".join(result)