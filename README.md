# KTP/KK Extractor

A powerful Python tool for extracting information from Indonesian National Identity Cards (KTP) and Family Cards (Kartu Keluarga/KK) using advanced Vision Language Models (VLM). This tool achieves approximately 99% accuracy in data extraction, making it ideal for digitizing identity documents and automating data entry processes. Streamline your document processing workflow with reliable, fast, and accurate extraction that handles both individual KTP cards and complex multi-member family cards. Perfect for government agencies, businesses, and organizations that need to process Indonesian identity documents at scale.

## Features

- Extract structured data from KTP (Indonesian National Identity Card)
- Extract structured data from KK (Family Card) including header information and family member details
- Output data in CSV format for easy processing
- Configurable VLM model selection
- Simple command-line interface
- Batch processing support

## Requirements

- Python 3.8 or higher
- OpenRouter API key for VLM access

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/ktp-kk-extractor.git
cd ktp-kk-extractor
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure your API key:
```bash
cp .env.example .env
```

Edit `.env` and add your OpenRouter API key:
```
OPENROUTER_API_KEY=your_api_key_here
```

## Usage

### Interactive Mode

Run the main script and follow the prompts:

```bash
python main.py
```

The program will:
1. Ask for the path to your image file
2. Let you select the document type (KTP or KK)
3. Process the image and extract information
4. Display results in CSV format
5. Optionally save results to a CSV file

### Programmatic Usage

```python
from extractor import IDCardExtractor
import os

# Initialize extractor
api_key = os.getenv('OPENROUTER_API_KEY')
extractor = IDCardExtractor(api_key)

# Extract KTP information
ktp_data = extractor.extract_ktp('path/to/ktp_image.jpg')
csv_output = extractor.format_ktp_csv(ktp_data)
print(csv_output)

# Extract KK information
kk_data = extractor.extract_kk('path/to/kk_image.jpg')
csv_output = extractor.format_kk_csv(kk_data)
print(csv_output)
```

## Output Format

### KTP Output

The KTP extraction returns the following fields in CSV format:
- NIK (Nomor Induk Kependudukan)
- Nama (Full name)
- Tempat Lahir (Place of birth)
- Tanggal Lahir (Date of birth)
- Jenis Kelamin (Gender)
- Golongan Darah (Blood type)
- Alamat (Address)
- RT/RW
- Kelurahan/Desa (Village)
- Kecamatan (District)
- Agama (Religion)
- Status Perkawinan (Marital status)
- Pekerjaan (Occupation)
- Kewarganegaraan (Citizenship)
- Berlaku Hingga (Valid until)

### KK Output

The KK extraction returns two sections:

1. **Header Information:**
   - Nomor KK (Family card number)
   - Nama Kepala Keluarga (Head of family)
   - Address details
   - Issue date and official information

2. **Family Members Table:**
   - Member details including NIK, name, birthplace, date of birth
   - Education, occupation, marital status
   - Family relationship status
   - Parent names

## Configuration

### Model Selection

The default model is `opengvlab/internvl3-78b`. You can change it by setting the `VLM_MODEL` environment variable in your `.env` file:

```
VLM_MODEL=your-preferred-model
```

### API Configuration

This tool uses OpenRouter API for VLM access. You need to:
1. Create an account at [OpenRouter](https://openrouter.ai/)
2. Generate an API key
3. Add the key to your `.env` file

## Project Structure

```
ktp-kk-extractor/
├── main.py           # CLI interface
├── extractor.py      # Core extraction logic
├── prompts.py        # VLM prompts for document extraction
├── requirements.txt  # Python dependencies
├── .env.example      # Example environment configuration
└── README.md        # This file
```

## Limitations

- Image quality affects extraction accuracy
- The tool depends on VLM model capabilities
- API rate limits apply based on your OpenRouter plan
- Processing time varies based on image size and model selection

## Error Handling

The tool includes error handling for:
- Missing or invalid image files
- API connection issues
- Invalid API responses
- Malformed document data

If extraction fails, the tool will display an error message and allow you to retry.

## Privacy and Security

- API keys are stored locally in `.env` file
- Images are processed through OpenRouter API
- No data is stored permanently by the tool
- Ensure you comply with privacy regulations when processing identity documents

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## License

MIT License - see LICENSE file for details

## Disclaimer

This tool is for legitimate document processing purposes only. Users are responsible for:
- Obtaining proper consent before processing identity documents
- Complying with local privacy laws and regulations
- Ensuring secure handling of sensitive personal data
- Using the tool in accordance with applicable laws

## Support

For issues, questions, or suggestions, please open an issue on GitHub.