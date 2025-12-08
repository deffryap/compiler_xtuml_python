def get_default_value(xtuml_type: str) -> str:
    """Mendapatkan nilai default untuk tipe data xtUML."""
    default_mapping = {
        'int': '0',
        'integer': '0',
        'string': '""',
        'datetime': 'None',
        'date': 'None',
        'bool': 'False',
        'boolean': 'False',
        'float': '0.0',
        'real': '0.0',
        'enum': '""',
        'string[]': '[]',
        'id': '0',
        'state': '""',
        'inst_ref': 'None',
    }
    return default_mapping.get(xtuml_type.lower(), 'None')

def get_python_type(xtuml_type: str) -> str:
    """Konversi tipe data xtUML ke Python type hint."""
    type_mapping = {
        'int': 'int',
        'integer': 'int',
        'string': 'str',
        'datetime': 'datetime',
        'date': 'date',
        'bool': 'bool',
        'boolean': 'bool',
        'float': 'float',
        'real': 'float',
        'enum': 'str',
        'string[]': 'List[str]',
        'id': 'int',
        'state': 'str',
        'inst_ref': 'Any',
    }
    return type_mapping.get(xtuml_type.lower(), 'Any')
