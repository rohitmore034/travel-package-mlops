
from huggingface_hub import HfApi, login, upload_file
import os
HF_TOKEN = os.environ.get("HF_TOKEN")
if not HF_TOKEN:
    raise RuntimeError("HF_TOKEN not found in env")
api = HfApi()
# If repo not exists, create (may fail if already exists)
try:
    api.create_repo(repo_id="rohitmore/travel-package-model-repo", repo_type="model", private=False)
except Exception as e:
    print("Repo creation skipped or exists:", e)
# Upload model artifact
api.upload_file(
    path_or_fileobj="models/best_model.pkl",
    path_in_repo="model/best_model.pkl",
    repo_id="rohitmore/travel-package-model-repo",
    repo_type="model"
)
print("Uploaded model artifact to rohitmore/travel-package-model-repo")
