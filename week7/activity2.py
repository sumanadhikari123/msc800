import csv
import json
import xml.etree.ElementTree as ET
from abc import ABC, abstractmethod

class Exporter(ABC):
    @abstractmethod
    def export(self, data, filename):
        pass

class CSVExporter(Exporter):
    def export(self, data, filename):
        with open(filename, 'w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)

class JSONExporter(Exporter):
    def export(self, data, filename):
        with open(filename, 'w') as file:
            json.dump(data, file, indent=4)

class XMLExporter(Exporter):
    def export(self, data, filename):
        root = ET.Element("data")
        for item in data:
            record = ET.SubElement(root, "record")
            for key, value in item.items():
                ET.SubElement(record, key).text = str(value)
        tree = ET.ElementTree(root)
        tree.write(filename, encoding='unicode', xml_declaration=True)

class ExporterFactory:
    @staticmethod
    def get_exporter(format_type):
        if format_type == 'csv':
            return CSVExporter()
        elif format_type == 'json':
            return JSONExporter()
        elif format_type == 'xml':
            return XMLExporter()
        else:
            raise ValueError("Unknown format")

# Sample data
data = [
    {"name": "Alice", "age": 30, "city": "New York"},
    {"name": "Bob", "age": 25, "city": "Los Angeles"},
    {"name": "Charlie", "age": 35, "city": "Chicago"}
]

if __name__ == "__main__":
    format_type = input("Enter export format (csv/json/xml): ").lower()
    filename = f"data.{format_type}"
    exporter = ExporterFactory.get_exporter(format_type)
    exporter.export(data, filename)
    print(f"Data exported to {filename}")
