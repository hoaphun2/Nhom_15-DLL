import json

notebook_path = "c:/Users/pc/Downloads/Nhom_15 - Vu_Viet_Long/notebooks/Main_Analytics.ipynb"

try:
    with open(notebook_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)
except Exception as e:
    print(f"Failed to read notebook: {e}")
    exit(1)

# Modify the first cell (code) to include XGBoost and F1_score
cell_0 = nb['cells'][0]
new_source = []

for line in cell_0['source']:
    if "from sklearn.metrics import classification_report, confusion_matrix, accuracy_score" in line:
        new_source.append("from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, f1_score\n")
        new_source.append("from xgboost import XGBClassifier\n")
    elif "\"Logistic Regression\": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=42))," in line:
        new_source.append("    \"Logistic_Regression\": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=42)),\n")
    elif "\"Random Forest\": RandomForestClassifier(n_estimators=100, random_state=42)" in line:
        new_source.append("    \"Random_Forest\": RandomForestClassifier(n_estimators=100, random_state=42),\n")
        new_source.append("    \"XGBoost\": XGBClassifier(use_label_encoder=False, eval_metric='logloss', random_state=42)\n")
    elif "results[name] = acc" in line:
        new_source.append("    f1 = f1_score(y_test, y_pred, average='weighted')\n")
        new_source.append("    results[name] = {'Accuracy': acc, 'F1_Score': f1}\n")
    elif "semi_acc = accuracy_score(y_test, y_pred_semi)" in line:
        new_source.append(line)
        new_source.append("semi_f1 = f1_score(y_test, y_pred_semi, average='weighted')\n")
        new_source.append("results['Semi_Supervised_SelfTraining'] = {'Accuracy': semi_acc, 'F1_Score': semi_f1}\n")
    else:
        new_source.append(line)

cell_0['source'] = new_source

# Create new chart cell
chart_mkd = {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "---\n",
    "## BỔ SUNG: SO SÁNH HIỆU NĂNG CÁC MÔ HÌNH (F1-SCORE)\n",
    "*Phần trực quan hóa so sánh F1-Score của các mô hình.*"
   ]
}

chart_code = {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd\n",
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "\n",
    "# Trực quan hóa F1-Score các mô hình\n",
    "res_df = pd.DataFrame(results).T.reset_index()\n",
    "res_df = res_df.rename(columns={'index': 'Model'})\n",
    "\n",
    "# Lọc các model cần thiết nếu có nhiều hơn\n",
    "target_models = ['Semi_Supervised_SelfTraining', 'Random_Forest', 'Logistic_Regression', 'XGBoost']\n",
    "res_df = res_df[res_df['Model'].isin(target_models)]\n",
    "res_df = res_df.sort_values(by='F1_Score', ascending=False)\n",
    "\n",
    "plt.figure(figsize=(10, 6))\n",
    "sns.barplot(x='F1_Score', y='Model', data=res_df, palette='viridis')\n",
    "plt.title('So sánh hiệu năng các mô hình (F1-Score)')\n",
    "plt.xlim(0, 1.0)\n",
    "plt.xlabel('F1_Score')\n",
    "plt.ylabel('Model')\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
}

nb['cells'].extend([chart_mkd, chart_code])

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)

print("Notebook updated.")
