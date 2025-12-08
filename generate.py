#!/usr/bin/env python3
"""
xtUML to Python Compiler/Generator - UNIVERSAL
===============================================
Compiler UNIVERSAL yang membaca SEMUA format model xtUML (JSON) 
dan menghasilkan kode Python yang dapat dijalankan.

Format yang Didukung:
1. Format Standard: { modelName, domain, classes, relationships }
2. Format Subsystem: { type: "subsystem", sub_name, model: [...] }
3. Format dengan StateMachine: { ..., stateMachine: { states, transitions } }
4. Format dengan Associations: { ..., model: [{ type: "association", ... }] }

Penggunaan:
    python generate.py [--model MODEL_FILE] [--output OUTPUT_DIR]
"""

import argparse
import os
import json
import re
from jinja2 import Environment, FileSystemLoader, select_autoescape


# --- Konfigurasi Default ---
# ubah berdasarkan json format yang diinginkan
DEFAULT_MODEL_FILE = 'xtumlVM.json'
DEFAULT_TEMPLATE_DIR = 'templates'
DEFAULT_OUTPUT_DIR = 'generated_xtumlVM_system'


def setup_jinja(template_dir: str) -> Environment:
    """Setup Jinja2 environment dengan template directory."""
    loader = FileSystemLoader(template_dir)
    env = Environment(
        loader=loader,
        trim_blocks=True,
        lstrip_blocks=True,
        keep_trailing_newline=True
    )
    return env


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


def parse_multiplicity(mult: str):
    """Parse multiplicity string seperti '1:0..*' atau '* : 1'."""
    if not mult:
        return {'from': '1', 'to': '1', 'from_many': False, 'to_many': False}
    mult = str(mult).replace(' ', '')
    parts = mult.split(':')
    if len(parts) == 2:
        return {
            'from': parts[0],
            'to': parts[1],
            'from_many': '*' in parts[0] or '..*' in parts[0],
            'to_many': '*' in parts[1] or '..*' in parts[1]
        }
    return {'from': '1', 'to': '1', 'from_many': False, 'to_many': False}


# ==============================================================================
# FORMAT NORMALIZATION - Handle berbagai format xtUML JSON
# ==============================================================================

def detect_format(data: dict) -> str:
    """Deteksi format JSON yang digunakan."""
    # Format 1: Standard - { modelName, classes, relationships }
    if 'classes' in data and isinstance(data.get('classes'), list):
        return 'standard'
    
    # Format 2: Subsystem - { type: "subsystem", sub_name, model: [...] }
    if data.get('type') == 'subsystem' and 'model' in data:
        return 'subsystem'
    
    # Format 3: Direct model array - [ { type: "class", ... }, ... ]
    if isinstance(data, list):
        return 'array'
    
    # Format 4: Package/Container - { name, elements: [...] }
    if 'elements' in data:
        return 'package'
    
    # Format 5: Has 'model' key with array
    if 'model' in data and isinstance(data.get('model'), list):
        return 'model_array'
    
    return 'unknown'


def normalize_attribute(attr: dict) -> dict:
    """Normalisasi atribut ke format standard."""
    # Cek berbagai kemungkinan nama key
    name = (
        attr.get('name') or 
        attr.get('attribute_name') or 
        attr.get('attributeName') or
        attr.get('attr_name') or
        'unnamed'
    )
    
    data_type = (
        attr.get('dataType') or 
        attr.get('data_type') or 
        attr.get('type') or
        attr.get('attr_type') or
        'string'
    )
    
    # Clean up dataType
    if isinstance(data_type, dict):
        data_type = data_type.get('name', 'string')
    
    # Cek identifier
    is_id = (
        attr.get('isIdentifier') or 
        attr.get('is_identifier') or 
        attr.get('isId') or 
        attr.get('is_id') or
        attr.get('identifier') or
        False
    )
    
    return {
        'name': name,
        'dataType': data_type,
        'isIdentifier': is_id
    }


def normalize_operation(op) -> dict:
    """Normalisasi operasi ke format standard."""
    # Jika operasi adalah string
    if isinstance(op, str):
        # Parse "methodName()" atau "methodName(param1, param2)"
        match = re.match(r'(\w+)\((.*)\)', op)
        if match:
            name = match.group(1)
            params_str = match.group(2)
            params = [p.strip() for p in params_str.split(',') if p.strip()]
            return {
                'name': name,
                'parameters': [{'name': p, 'dataType': 'Any'} for p in params],
                'returnType': 'None'
            }
        else:
            return {'name': op, 'parameters': [], 'returnType': 'None'}
    
    # Jika operasi adalah dict
    if isinstance(op, dict):
        name = (
            op.get('name') or 
            op.get('operation_name') or 
            op.get('operationName') or 
            op.get('op_name') or
            'unnamed_op'
        )
        
        params = op.get('parameters', op.get('params', []))
        if isinstance(params, list):
            params = [
                {
                    'name': p.get('name', p.get('param_name', f'param{i}')),
                    'dataType': p.get('dataType', p.get('data_type', p.get('type', 'Any')))
                }
                for i, p in enumerate(params)
            ]
        else:
            params = []
        
        return_type = op.get('returnType', op.get('return_type', 'None'))
        
        return {
            'name': name,
            'parameters': params,
            'returnType': return_type
        }
    
    return {'name': 'unknown', 'parameters': [], 'returnType': 'None'}


def normalize_class(cls: dict) -> dict:
    """Normalisasi kelas ke format standard."""
    # Get class name
    class_name = (
        cls.get('className') or 
        cls.get('class_name') or 
        cls.get('name') or
        cls.get('Name') or
        'UnknownClass'
    )
    
    # Get key letters (abbreviation)
    key_letters = (
        cls.get('keyLetters') or 
        cls.get('key_letters') or 
        cls.get('KL') or
        cls.get('abbreviation') or
        cls.get('abbrev') or
        class_name[:3].upper()
    )
    
    # Get description
    description = (
        cls.get('description') or 
        cls.get('desc') or
        ''
    )
    
    # Normalize attributes
    raw_attrs = cls.get('attributes', cls.get('attribute', []))
    if isinstance(raw_attrs, dict):
        raw_attrs = [raw_attrs]
    attributes = [normalize_attribute(attr) for attr in raw_attrs if isinstance(attr, dict)]
    
    # Normalize operations
    raw_ops = cls.get('operations', cls.get('operation', cls.get('methods', [])))
    if isinstance(raw_ops, dict):
        raw_ops = [raw_ops]
    operations = [normalize_operation(op) for op in raw_ops]
    
    # Get state machine if exists
    state_machine = cls.get('stateMachine', cls.get('state_machine', None))
    
    return {
        'className': class_name,
        'keyLetters': key_letters,
        'description': description,
        'attributes': attributes,
        'operations': operations,
        'stateMachine': state_machine
    }


def normalize_relationship(rel: dict, rel_id: int = 0) -> dict:
    """Normalisasi relasi ke format standard."""
    # Get relationship ID
    rid = (
        rel.get('id') or 
        rel.get('rel_id') or 
        rel.get('relationship_id') or
        f'R{rel_id}'
    )
    
    # Get from/to class
    from_class = (
        rel.get('fromClass') or 
        rel.get('from_class') or 
        rel.get('source') or
        rel.get('class1') or
        ''
    )
    
    to_class = (
        rel.get('toClass') or 
        rel.get('to_class') or 
        rel.get('target') or
        rel.get('class2') or
        ''
    )
    
    # Get multiplicity
    multiplicity = (
        rel.get('multiplicity') or 
        rel.get('mult') or 
        rel.get('cardinality') or
        '1:1'
    )
    
    # Get meaning/phrase
    meaning = (
        rel.get('meaning') or 
        rel.get('phrase') or 
        rel.get('description') or
        rel.get('verbPhrase') or
        rel.get('verb_phrase') or
        ''
    )
    
    return {
        'id': rid,
        'fromClass': from_class,
        'toClass': to_class,
        'multiplicity': multiplicity,
        'meaning': meaning
    }


def extract_relationships_from_associations(model_array: list) -> list:
    """Ekstrak relasi dari format associations dalam model array."""
    relationships = []
    rel_counter = 1
    
    for item in model_array:
        if not isinstance(item, dict):
            continue
            
        item_type = item.get('type', '').lower()
        
        if item_type == 'association':
            # Format: { type: "association", class: [class1, class2], ... }
            # atau { type: "association", class: [{class_name, class_id, class_multiplicity}, ...] }
            classes = item.get('class', item.get('classes', []))
            if len(classes) >= 2:
                # Handle jika class adalah string atau dict
                class1 = classes[0]
                class2 = classes[1]
                
                if isinstance(class1, dict):
                    from_class = class1.get('class_name', class1.get('name', ''))
                    from_mult = class1.get('class_multiplicity', '1')
                else:
                    from_class = class1
                    from_mult = '1'
                
                if isinstance(class2, dict):
                    to_class = class2.get('class_name', class2.get('name', ''))
                    to_mult = class2.get('class_multiplicity', '1')
                else:
                    to_class = class2
                    to_mult = '1'
                
                # Build multiplicity string
                multiplicity = f"{from_mult}:{to_mult}"
                
                rel = {
                    'id': item.get('name', item.get('id', f'R{rel_counter}')),
                    'fromClass': from_class,
                    'toClass': to_class,
                    'multiplicity': multiplicity,
                    'meaning': item.get('meaning', item.get('phrase', ''))
                }
                relationships.append(rel)
                rel_counter += 1
        elif item_type == 'relationship' or item_type == 'rel':
            relationships.append(normalize_relationship(item, rel_counter))
            rel_counter += 1
    
    return relationships


def normalize_model(data: dict) -> dict:
    """
    Normalisasi model ke format standard.
    
    Format output standard:
    {
        'modelName': str,
        'domain': { 'name': str, 'description': str },
        'classes': [ ... normalized classes ... ],
        'relationships': [ ... normalized relationships ... ]
    }
    """
    format_type = detect_format(data)
    print(f"    Format terdeteksi: {format_type}")
    
    normalized = {
        'modelName': '',
        'domain': {'name': '', 'description': ''},
        'classes': [],
        'relationships': []
    }
    
    # =========================================================================
    # FORMAT 1: STANDARD - { modelName, classes, relationships }
    # =========================================================================
    if format_type == 'standard':
        normalized['modelName'] = data.get('modelName', data.get('model_name', 'Model'))
        
        domain = data.get('domain', {})
        if isinstance(domain, dict):
            normalized['domain'] = {
                'name': domain.get('name', ''),
                'description': domain.get('description', '')
            }
        elif isinstance(domain, str):
            normalized['domain'] = {'name': domain, 'description': ''}
        
        # Normalize classes
        for cls in data.get('classes', []):
            normalized['classes'].append(normalize_class(cls))
        
        # Normalize relationships
        for i, rel in enumerate(data.get('relationships', [])):
            normalized['relationships'].append(normalize_relationship(rel, i+1))
    
    # =========================================================================
    # FORMAT 2: SUBSYSTEM - { type: "subsystem", sub_name, model: [...] }
    # =========================================================================
    elif format_type == 'subsystem':
        normalized['modelName'] = data.get('sub_name', data.get('name', 'Subsystem'))
        normalized['domain'] = {
            'name': data.get('sub_name', ''),
            'description': data.get('description', '')
        }
        
        model_array = data.get('model', [])
        
        # Extract classes
        for item in model_array:
            if isinstance(item, dict):
                item_type = item.get('type', '').lower()
                if item_type == 'class':
                    normalized['classes'].append(normalize_class(item))
        
        # Extract relationships from associations
        normalized['relationships'] = extract_relationships_from_associations(model_array)
    
    # =========================================================================
    # FORMAT 3: MODEL_ARRAY - { name, model: [...] }
    # =========================================================================
    elif format_type == 'model_array':
        normalized['modelName'] = data.get('name', data.get('model_name', 'Model'))
        normalized['domain'] = {
            'name': data.get('name', ''),
            'description': data.get('description', '')
        }
        
        model_array = data.get('model', [])
        
        for item in model_array:
            if isinstance(item, dict):
                item_type = item.get('type', '').lower()
                if item_type == 'class':
                    normalized['classes'].append(normalize_class(item))
                elif item_type in ('association', 'relationship', 'rel'):
                    normalized['relationships'].append(
                        normalize_relationship(item, len(normalized['relationships'])+1)
                    )
        
        # Also try extract from associations
        assoc_rels = extract_relationships_from_associations(model_array)
        for rel in assoc_rels:
            if rel not in normalized['relationships']:
                normalized['relationships'].append(rel)
    
    # =========================================================================
    # FORMAT 4: PACKAGE - { name, elements: [...] }
    # =========================================================================
    elif format_type == 'package':
        normalized['modelName'] = data.get('name', 'Package')
        normalized['domain'] = {'name': data.get('name', ''), 'description': ''}
        
        for elem in data.get('elements', []):
            if isinstance(elem, dict):
                elem_type = elem.get('type', '').lower()
                if elem_type == 'class':
                    normalized['classes'].append(normalize_class(elem))
                elif elem_type in ('association', 'relationship'):
                    normalized['relationships'].append(
                        normalize_relationship(elem, len(normalized['relationships'])+1)
                    )
    
    # =========================================================================
    # FORMAT 5: ARRAY - [ { type: "class", ... }, ... ]
    # =========================================================================
    elif format_type == 'array' and isinstance(data, list):
        normalized['modelName'] = 'Model'
        normalized['domain'] = {'name': 'Domain', 'description': ''}
        
        for item in data:
            if isinstance(item, dict):
                item_type = item.get('type', '').lower()
                if item_type == 'class':
                    normalized['classes'].append(normalize_class(item))
                elif item_type in ('association', 'relationship'):
                    normalized['relationships'].append(
                        normalize_relationship(item, len(normalized['relationships'])+1)
                    )
    
    # =========================================================================
    # FORMAT UNKNOWN - Try to extract what we can
    # =========================================================================
    else:
        print(f"    WARNING: Format tidak dikenali, mencoba ekstraksi manual...")
        normalized['modelName'] = data.get('modelName', data.get('name', 'Unknown'))
        
        # Try to find classes in various places
        for key in ['classes', 'class', 'model', 'elements', 'entities']:
            if key in data and isinstance(data[key], list):
                for item in data[key]:
                    if isinstance(item, dict):
                        normalized['classes'].append(normalize_class(item))
                break
        
        # Try to find relationships
        for key in ['relationships', 'relations', 'associations', 'links']:
            if key in data and isinstance(data[key], list):
                for i, item in enumerate(data[key]):
                    if isinstance(item, dict):
                        normalized['relationships'].append(normalize_relationship(item, i+1))
                break
    
    return normalized


def process_relationships(model: dict) -> dict:
    """Proses relasi dan buat mapping untuk setiap kelas."""
    rel_map = {}
    relationships = model.get('relationships', [])
    
    for rel in relationships:
        from_class = rel.get('fromClass', '')
        to_class = rel.get('toClass', '')
        
        # Skip jika from_class atau to_class bukan string
        if not isinstance(from_class, str) or not isinstance(to_class, str):
            continue
        if not from_class or not to_class:
            continue
        
        rel_id = rel.get('id', 'R0')
        mult = parse_multiplicity(rel.get('multiplicity', '1:1'))
        meaning = rel.get('meaning', '')
        
        # Mapping untuk from_class
        if from_class not in rel_map:
            rel_map[from_class] = []
        rel_map[from_class].append({
            'rel_id': rel_id,
            'target_class': to_class,
            'is_many': mult['to_many'],
            'direction': 'outgoing',
            'meaning': meaning
        })
        
        # Mapping untuk to_class (reverse relationship)
        if to_class not in rel_map:
            rel_map[to_class] = []
        rel_map[to_class].append({
            'rel_id': rel_id,
            'target_class': from_class,
            'is_many': mult['from_many'],
            'direction': 'incoming',
            'meaning': f'reverse of {meaning}'
        })
    
    return rel_map


def deduplicate_classes(classes: list) -> list:
    """Hapus duplikat kelas berdasarkan className, gabungkan operations."""
    seen = {}
    for cls in classes:
        name = cls['className']
        if name not in seen:
            seen[name] = cls.copy()
            seen[name]['operations'] = list(cls.get('operations', []))
        else:
            # Gabungkan operations
            existing_ops = {op['name'] for op in seen[name].get('operations', [])}
            for op in cls.get('operations', []):
                if op['name'] not in existing_ops:
                    seen[name]['operations'].append(op)
    return list(seen.values())


def generate_code(model_file: str, template_dir: str, output_dir: str) -> None:
    """Fungsi utama untuk generate kode Python dari model xtUML."""
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(base_dir, model_file)
    template_path = os.path.join(base_dir, template_dir)
    output_path = os.path.join(base_dir, output_dir)
    
    print("=" * 60)
    print("xtUML to Python Compiler - UNIVERSAL")
    print("=" * 60)
    
    # 1. Load Model
    print(f"\n[1] Memuat model dari: {model_path}")
    try:
        with open(model_path, 'r', encoding='utf-8') as f:
            raw_model = json.load(f)
    except FileNotFoundError:
        print(f"ERROR: File model '{model_path}' tidak ditemukan.")
        return
    except json.JSONDecodeError as e:
        print(f"ERROR: Gagal parse JSON: {e}")
        return
    
    # 2. Normalize Model (UNIVERSAL FORMAT SUPPORT)
    print(f"\n[2] Menormalisasi model...")
    model = normalize_model(raw_model)
    
    print(f"    Model: {model.get('modelName', 'Unknown')}")
    print(f"    Domain: {model.get('domain', {}).get('name', 'Unknown')}")
    
    # 3. Setup Jinja Environment
    print(f"\n[3] Memuat templates dari: {template_path}")
    if not os.path.isdir(template_path):
        print(f"ERROR: Direktori template '{template_path}' tidak ditemukan.")
        return
    
    env = setup_jinja(template_path)
    
    # Register custom filters
    env.filters['python_type'] = get_python_type
    env.filters['default_value'] = get_default_value
    env.filters['lower'] = str.lower
    
    # 4. Process Model
    print(f"\n[4] Memproses model...")
    
    # Deduplicate classes
    classes = deduplicate_classes(model.get('classes', []))
    print(f"    Kelas terdeteksi: {len(classes)}")
    for cls in classes:
        print(f"      - {cls['className']}: {len(cls.get('attributes', []))} atribut, {len(cls.get('operations', []))} operasi")
    
    # Process relationships
    relationships = model.get('relationships', [])
    rel_map = process_relationships(model)
    print(f"    Relasi terdeteksi: {len(relationships)}")
    for rel in relationships:
        print(f"      - {rel['id']}: {rel['fromClass']} -> {rel['toClass']} ({rel.get('meaning', '')})")
    
    # 5. Create Output Directory
    os.makedirs(output_path, exist_ok=True)
    print(f"\n[5] Direktori output: {output_path}")
    
    # 6. Generate Class Files
    print(f"\n[6] Generate file kelas...")
    class_template = env.get_template('class.py.jinja2')
    
    class_names = []
    for cls in classes:
        class_name = cls['className']
        class_names.append(class_name)
        
        # Get relationships for this class
        cls_relationships = rel_map.get(class_name, [])
        
        # Render template
        content = class_template.render(
            cls=cls,
            relationships=cls_relationships,
            all_relationships=relationships,
            model=model,
            get_python_type=get_python_type,
            get_default_value=get_default_value
        )
        
        # Write file
        file_path = os.path.join(output_path, f"{class_name.lower()}.py")
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"    ✓ {file_path}")
    
    # 6. Generate Runtime
    print(f"\n[7] Generate runtime.py...")
    runtime_template = env.get_template('runtime.py.jinja2')
    runtime_content = runtime_template.render(
        classes=classes,
        class_names=class_names,
        relationships=relationships,
        rel_map=rel_map
    )
    runtime_path = os.path.join(output_path, 'runtime.py')
    with open(runtime_path, 'w', encoding='utf-8') as f:
        f.write(runtime_content)
    print(f"    ✓ {runtime_path}")
    
    # 8. Generate Main
    print(f"\n[8] Generate main.py...")
    main_template = env.get_template('main.py.jinja2')
    main_content = main_template.render(
        classes=classes,
        class_names=class_names,
        relationships=relationships,
        model=model
    )
    main_path = os.path.join(output_path, 'main.py')
    with open(main_path, 'w', encoding='utf-8') as f:
        f.write(main_content)
    print(f"    ✓ {main_path}")
    
    # 9. Generate __init__.py
    print(f"\n[9] Generate __init__.py...")
    init_content = f'''"""
{model.get('modelName', 'Generated System')}
{'=' * 40}
Domain: {model.get('domain', {}).get('name', 'Unknown')}
Description: {model.get('domain', {}).get('description', '')}

Generated from xtUML model.
"""

'''
    for name in class_names:
        init_content += f"from .{name.lower()} import {name}\n"
    
    init_path = os.path.join(output_path, '__init__.py')
    with open(init_path, 'w', encoding='utf-8') as f:
        f.write(init_content)
    print(f"    ✓ {init_path}")
    
    # Done!
    print("\n" + "=" * 60)
    print("GENERASI SELESAI!")
    print("=" * 60)
    print(f"\nUntuk menjalankan sistem:")
    print(f"  cd {output_path}")
    print(f"  python main.py")


def main():
    parser = argparse.ArgumentParser(
        description='xtUML to Python Compiler',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Contoh penggunaan:
  python generate.py
  python generate.py --model mymodel.json
  python generate.py --model mymodel.json --output ./myproject
        '''
    )
    parser.add_argument(
        '--model', '-m',
        default=DEFAULT_MODEL_FILE,
        help=f'File model xtUML JSON (default: {DEFAULT_MODEL_FILE})'
    )
    parser.add_argument(
        '--templates', '-t',
        default=DEFAULT_TEMPLATE_DIR,
        help=f'Direktori templates (default: {DEFAULT_TEMPLATE_DIR})'
    )
    parser.add_argument(
        '--output', '-o',
        default=DEFAULT_OUTPUT_DIR,
        help=f'Direktori output (default: {DEFAULT_OUTPUT_DIR})'
    )
    
    args = parser.parse_args()
    generate_code(args.model, args.templates, args.output)


if __name__ == '__main__':
    main()
