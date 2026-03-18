import os

repo_dir = "c:/Users/pc/Downloads/Nhom_15 - Vu_Viet_Long/"

# Create directories according to Project Repo Structure in Rubric
dirs = [
    "configs",
    "data/raw",
    "data/processed",
    "outputs/figures",
    "outputs/tables",
    "outputs/models",
    "outputs/reports",
    "scripts",
    "src/data",
    "src/features",
    "src/mining",
    "src/models",
    "src/evaluation",
    "src/visualization"
]

for d in dirs:
    os.makedirs(os.path.join(repo_dir, d), exist_ok=True)

# Create __init__.py files
init_dirs = ["src", "src/data", "src/features", "src/mining", "src/models", "src/evaluation", "src/visualization"]
for i in init_dirs:
    init_file_path = os.path.join(repo_dir, i, "__init__.py")
    if not os.path.exists(init_file_path):
        with open(init_file_path, "w") as f:
            pass

print("Cấu trúc thư mục đã được khởi tạo thành công.")
