import json
notebook_path = "c:/Users/pc/Downloads/Nhom_15 - Vu_Viet_Long/notebooks/Main_Analytics.ipynb"

try:
    with open(notebook_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)

    # Clean outputs to remove "red" warning texts
    for cell in nb['cells']:
        if cell['cell_type'] == 'code':
            cell['outputs'] = []
            cell['execution_count'] = None

    # Check for duplicate added cells at the end. We added 4 items twice.
    # The last 8 cells might be the duplicated EDA and Clustering.
    if len(nb['cells']) >= 8:
        last_8 = nb['cells'][-8:]
        # If the 4th from last and 8th from last are the same markdown...
        if last_8[0].get('source') == last_8[4].get('source') and 'BỔ SUNG' in str(last_8[0].get('source')):
            # It's duplicated, remove the first 4 of the last 8
            nb['cells'] = nb['cells'][:-8] + nb['cells'][-4:]

    # Also, let's fix the LogisticRegression code block to avoid the warning entirely
    # We can inject imports for StandardScaler and pipeline
    for cell in nb['cells']:
        if cell['cell_type'] == 'code':
            source = cell['source']
            for i, line in enumerate(source):
                if 'from sklearn.tree import DecisionTreeClassifier' in line:
                    # After this, add standard scaler
                    source.insert(i+1, "from sklearn.preprocessing import StandardScaler\n")
                    source.insert(i+2, "from sklearn.pipeline import make_pipeline\n")
                    break
            
            for i, line in enumerate(source):
                if 'LogisticRegression(max_iter=1000' in line:
                    source[i] = line.replace('LogisticRegression(max_iter=1000, random_state=42)', 'make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=42))')
            
            cell['source'] = source

    with open(notebook_path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=1, ensure_ascii=False)
    print("Cleaned up red outputs and duplicate cells!")
except Exception as e:
    print("Error:", e)
