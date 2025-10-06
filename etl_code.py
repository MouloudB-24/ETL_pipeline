import glob
import pandas as pd
import xml.etree.ElementTree as ET
from datetime import datetime


log_file = "log_file.txt"
target_file = "transformed_data.csv"

# --- EXTRACTION DES DONNEES ---
def extract_from_csv(file_to_process):
    df = pd.read_csv(file_to_process)
    return df


def extract_from_json(file_to_process):
    df = pd.read_json(file_to_process, lines=True)
    return df


def extract_from_xml(file_to_process):
    df = pd.DataFrame(columns=["name", "height", "weight"])
    tree = ET.parse(file_to_process)
    root = tree.getroot()
    for person in root:
        name = person.find("name").text
        height = float(person.find("height").text)
        weight = float(person.find("weight").text)
        df = pd.concat([df, pd.DataFrame([{"name": name, "height": height, "weight": weight}])], ignore_index=True)
    return df


def extract():
    extracted_data = pd.DataFrame(columns=["name", "height", "weight"])
    
    # process all csv files, except the file
    for csvfile in glob.glob("data/*.csv"):
        if csvfile != target_file:
            extracted_data = pd.concat([extracted_data, pd.DataFrame(extract_from_csv(csvfile))], ignore_index=True)
    
    # process json files
    for jsonfile in glob.glob("data/*.json"):
        extracted_data = pd.concat([extracted_data, pd.DataFrame(extract_from_json(jsonfile))], ignore_index=True)
        
    # process all xml files
    for xmlfile in glob.glob("data/*.xml"):
        extracted_data = pd.concat([extracted_data, pd.DataFrame(extract_from_xml(xmlfile))], ignore_index=True)
        
    return extracted_data


if __name__ == "__main__":
    print(extract())