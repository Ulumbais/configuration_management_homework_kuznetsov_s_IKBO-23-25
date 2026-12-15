"""Преобразование конфигурации в XML."""

import xml.etree.ElementTree as et


def fill_element(element, value):
    """Заполняет XML-элемент значением конфигурации."""
    if isinstance(value, dict):
        for name, item in value.items():
            child = et.SubElement(element, name)
            fill_element(child, item)

    elif isinstance(value, list):
        for item in value:
            child = et.SubElement(element, "item")
            fill_element(child, item)

    else:
        element.text = str(value)


def to_xml(data):
    """Преобразует данные в XML-строку."""
    root = et.Element("config")
    fill_element(root, data)
    et.indent(root, space="    ")
    return et.tostring(root, encoding="unicode")
