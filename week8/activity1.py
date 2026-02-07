import csv
import json
import xml.etree.ElementTree as ET
import sqlite3
from abc import ABC, abstractmethod
from typing import List, Dict


# Strategy: Exporter interface + concrete strategies
class Exporter(ABC):
    @abstractmethod
    def export(self, data: List[Dict], filename: str) -> None:
        pass


class CSVExporter(Exporter):
    def export(self, data: List[Dict], filename: str) -> None:
        if not data:
            return
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(data[0].keys()))
            writer.writeheader()
            writer.writerows(data)


class JSONExporter(Exporter):
    def export(self, data: List[Dict], filename: str) -> None:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)


class XMLExporter(Exporter):
    def export(self, data: List[Dict], filename: str) -> None:
        root = ET.Element("data")
        for item in data:
            record = ET.SubElement(root, "record")
            for k, v in item.items():
                child = ET.SubElement(record, k)
                child.text = str(v)
        tree = ET.ElementTree(root)
        tree.write(filename, encoding="utf-8", xml_declaration=True)


# Factory (improved): registry-based factory to avoid long conditionals
class ExporterFactory:
    _registry = {}

    @classmethod
    def register(cls, key: str, exporter_cls):
        cls._registry[key.lower()] = exporter_cls

    @classmethod
    def get_exporter(cls, key: str) -> Exporter:
        exporter_cls = cls._registry.get(key.lower())
        if not exporter_cls:
            raise ValueError(f"Unknown exporter type: {key}")
        return exporter_cls()


# Register built-in exporters
ExporterFactory.register("csv", CSVExporter)
ExporterFactory.register("json", JSONExporter)
ExporterFactory.register("xml", XMLExporter)


# DAO: simple data access object for student records
class StudentDAO:
    def __init__(self, db_name: str = ":memory:"):
        self.conn = sqlite3.connect(db_name)
        self._create_table()

    def _create_table(self) -> None:
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS student (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                score INTEGER NOT NULL
            )
            """
        )
        self.conn.commit()

    def insert_students(self, rows: List[Dict]) -> None:
        with self.conn:
            self.conn.executemany(
                "INSERT OR REPLACE INTO student (id, name, score) VALUES (?, ?, ?)",
                [(r["id"], r["name"], r["score"]) for r in rows],
            )

    def top_n(self, n: int = 3) -> List[Dict]:
        cur = self.conn.execute(
            "SELECT id, name, score FROM student ORDER BY score DESC LIMIT ?", (n,)
        )
        return [{"id": r[0], "name": r[1], "score": r[2]} for r in cur.fetchall()]

    def close(self) -> None:
        self.conn.close()


# Demonstration harness
def main():
    data = [
        {"name": "Alice", "age": 30, "city": "New York"},
        {"name": "Bob", "age": 25, "city": "Los Angeles"},
        {"name": "Charlie", "age": 35, "city": "Chicago"},
    ]

    # Use Factory + Strategy: get exporters and export into files
    for fmt in ("csv", "json", "xml"):
        exporter = ExporterFactory.get_exporter(fmt)
        filename = f"example_data.{fmt}"
        exporter.export(data, filename)
        print(f"Exported {len(data)} records to {filename}")

    # Use DAO: store and query student records
    students = [
        {"id": 101, "name": "Ram", "score": 78},
        {"id": 102, "name": "Amit", "score": 45},
        {"id": 103, "name": "Ravi", "score": 62},
        {"id": 104, "name": "Hari", "score": 88},
        {"id": 105, "name": "Priya", "score": 49},
    ]

    dao = StudentDAO()
    dao.insert_students(students)
    top = dao.top_n(3)
    print("Top 3 students:")
    for s in top:
        print(f"ID: {s['id']}, Name: {s['name']}, Score: {s['score']}")
    dao.close()


if __name__ == "__main__":
    main()
