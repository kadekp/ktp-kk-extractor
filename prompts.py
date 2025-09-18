KTP_FIELDS = [
    "nik",
    "nama",
    "tempat_lahir",
    "tanggal_lahir",
    "jenis_kelamin",
    "golongan_darah",
    "alamat",
    "rt_rw",
    "kelurahan_desa",
    "kecamatan",
    "agama",
    "status_perkawinan",
    "pekerjaan",
    "kewarganegaraan",
    "berlaku_hingga"
]

KK_FIELDS = [
    "nomor_kk",
    "nama_kepala_keluarga",
    "alamat",
    "rt_rw",
    "kelurahan_desa",
    "kecamatan",
    "kabupaten_kota",
    "kode_pos",
    "provinsi",
    "dikeluarkan_tanggal",
    "kepala_dinas",
    "nip_kepala_dinas"
]

KK_MEMBER_FIELDS = [
    "no",
    "nama_lengkap",
    "nik",
    "jenis_kelamin",
    "tempat_lahir",
    "tanggal_lahir",
    "agama",
    "pendidikan",
    "jenis_pekerjaan",
    "status_perkawinan",
    "status_hubungan",
    "kewarganegaraan",
    "ayah",
    "ibu"
]

def get_ktp_prompt():
    return f"""Extract the following information from this Indonesian National Identity Card (KTP):

Fields to extract:
- NIK (Nomor Induk Kependudukan)
- Nama (Full name)
- Tempat Lahir (Place of birth)
- Tanggal Lahir (Date of birth - format: DD-MM-YYYY)
- Jenis Kelamin (Gender: LAKI-LAKI or PEREMPUAN)
- Golongan Darah (Blood type, if present)
- Alamat (Street address)
- RT/RW
- Kel/Desa (Village)
- Kecamatan (District)
- Agama (Religion)
- Status Perkawinan (Marital status)
- Pekerjaan (Occupation)
- Kewarganegaraan (Citizenship)
- Berlaku Hingga (Valid until)

Please provide the information in this exact format:
NIK: [value]
NAMA: [value]
TEMPAT_LAHIR: [value]
TANGGAL_LAHIR: [value]
JENIS_KELAMIN: [value]
GOLONGAN_DARAH: [value or "-" if not present]
ALAMAT: [value]
RT_RW: [value]
KELURAHAN_DESA: [value]
KECAMATAN: [value]
AGAMA: [value]
STATUS_PERKAWINAN: [value]
PEKERJAAN: [value]
KEWARGANEGARAAN: [value]
BERLAKU_HINGGA: [value]

Important: If any field is not visible or cannot be read, use "-" as the value."""

def get_kk_prompt():
    return """Extract the following information from this Indonesian Family Card (Kartu Keluarga):

Header Information:
- Nomor KK (Family card number)
- Nama Kepala Keluarga (Head of family name)
- Alamat (Address)
- RT/RW
- Desa/Kelurahan (Village)
- Kecamatan (District)
- Kabupaten/Kota (Regency/City)
- Kode Pos (Postal code)
- Provinsi (Province)
- Dikeluarkan Tanggal (Issue date)
- Kepala Dinas (Head of department)
- NIP Kepala Dinas (NIP of department head)

Please provide the header information in this format:
NOMOR_KK: [value]
NAMA_KEPALA_KELUARGA: [value]
ALAMAT: [value]
RT_RW: [value]
KELURAHAN_DESA: [value]
KECAMATAN: [value]
KABUPATEN_KOTA: [value]
KODE_POS: [value]
PROVINSI: [value]
DIKELUARKAN_TANGGAL: [value]
KEPALA_DINAS: [value]
NIP_KEPALA_DINAS: [value]

Family Members Table:
For each family member in the table, extract:
- No (Number)
- Nama Lengkap (Full name)
- NIK (Identity number)
- Jenis Kelamin (Gender)
- Tempat Lahir (Place of birth)
- Tanggal Lahir (Date of birth)
- Agama (Religion)
- Pendidikan (Education)
- Jenis Pekerjaan (Occupation)
- Status Perkawinan (Marital status)
- Status Hubungan Dalam Keluarga (Family relationship status)
- Kewarganegaraan (Citizenship)
- Nama Ayah (Father's name)
- Nama Ibu (Mother's name)

For each family member, provide in this format:
MEMBER_[number]:
NO: [value]
NAMA_LENGKAP: [value]
NIK: [value]
JENIS_KELAMIN: [value]
TEMPAT_LAHIR: [value]
TANGGAL_LAHIR: [value]
AGAMA: [value]
PENDIDIKAN: [value]
JENIS_PEKERJAAN: [value]
STATUS_PERKAWINAN: [value]
STATUS_HUBUNGAN: [value]
KEWARGANEGARAAN: [value]
AYAH: [value]
IBU: [value]

Important: If any field is not visible or cannot be read, use "-" as the value."""