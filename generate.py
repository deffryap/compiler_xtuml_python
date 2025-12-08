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
import parser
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
    model = parser.normalize_model(raw_model)
    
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
    classes = parser.deduplicate_classes(model.get('classes', []))
    print(f"    Kelas terdeteksi: {len(classes)}")
    for cls in classes:
        print(f"      - {cls['className']}: {len(cls.get('attributes', []))} atribut, {len(cls.get('operations', []))} operasi")
    
    # Process relationships
    relationships = model.get('relationships', [])
    rel_map = parser.process_relationships(model)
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
