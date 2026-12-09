"""Преобразование конфигурации в XML."""

import xml.etree.ElementTree as ET


def fill_element(element, value):
    """Заполняет XML-элемент значением конфигурации."""
    if isinstance(value, dict):
        for name, item in value.items():
            child = ET.SubElement(element, name)
            fill_element(child, item)

    elif isinstance(value, list):
        for item in value:
            child = ET.SubElement(element, "item")
            fill_element(child, item)

    else:
        element.text = str(value)


def to_xml(data):
    """Преобразует данные в XML-строку."""
    root = ET.Element("config")
    fill_element(root, data)
    ET.indent(root, space="    ")
    return ET.tostring(root, encoding="unicode")
