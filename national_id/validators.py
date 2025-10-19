import datetime
from typing import Dict, Any
GOV_CODES = {
    "01": "Cairo",
    "02": "Alexandria",
    "03": "Port Said",
    "04": "Suez",
    "11": "Damietta",
    "12": "Dakahlia",
    "13": "Sharqia",
    "14": "Qalyubia",
    "15": "Kafr El Sheikh",
    "16": "Gharbia",
    "17": "Menoufia",
    "18": "Beheira",
    "19": "Ismailia",
    "21": "Giza",
    "22": "Beni Suef",
    "23": "Fayoum",
    "24": "Minya",
    "25": "Assiut",
    "26": "Sohag",
    "27": "Qena",
    "28": "Aswan",
    "29": "Luxor",
    "31":"Red Sea",
    "32":"New Valley",
    "33":"Matrouh",
    "34":"North Sinai",
    "35":"South Sinai",
    "88": "Outside the Republic",
}

def validate_and_extract(national_id: str) -> Dict[str, Any]:
    result = {
        "input": national_id,
        "valid_format": False,
        "errors": [],
        "birthdate": None,
        "governorate_code": None,
        "governorate_name": None,
        "gender": None,
        "serial": None,
        "century": None,
    }

    if not national_id or not national_id.isdigit():
        result["errors"].append("ID must be digits only.")
        return result

    if len(national_id) != 14:
        result["errors"].append("ID must be 14 digits.")
        return result

    result["valid_format"] = True

    century_digit = national_id[0]
    yy = national_id[1:3]
    mm = national_id[3:5]
    dd = national_id[5:7]

    try:
        century = int(century_digit)
        result["century"] = century
        if century == 2:
            year = 1900 + int(yy)
        elif century == 3:
            year = 2000 + int(yy)
        else:
            year = 1900 + int(yy)
            result["checksum_note"] = f"Unknown century digit {century_digit}; assumed {year//100*100}"
    except ValueError:
        result["errors"].append("Invalid century digit.")
        return result

    try:
        m = int(mm)
        d = int(dd)
        birthdate = datetime.date(year, m, d)
        result["birthdate"] = birthdate.isoformat()
    except ValueError:
        result["errors"].append("Invalid birth date in ID.")

    gov_code = national_id[7:9]
    result["governorate_code"] = gov_code
    result["governorate_name"] = GOV_CODES.get(gov_code, "Unknown")

    serial = national_id[9:13]
    result["serial"] = serial

    try:
        result["gender"] = "male" if (int(serial[-1]) % 2 == 1) else "female"
    except Exception:
        result["gender"] = None

    return result
