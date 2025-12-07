
from huggingface_hub import HfApi, upload_file
api = HfApi()
api.upload_file(
    path_or_fileobj="deployment/app.py",
    path_in_repo="app/app.py",
    repo_id="rohitmore/travel-package-model-repo",
    repo_type="model"
)

api.upload_file(
    path_or_fileobj="requirements.txt",
    path_in_repo="app/requirements.txt",
    repo_id="rohitmore/travel-package-model-repo",
    repo_type="model"
)

api.upload_file(
    path_or_fileobj="Dockerfile",
    path_in_repo="app/Dockerfile",
    repo_id="rohitmore/travel-package-model-repo",
    repo_type="model"
)
print("Uploaded deployment files to rohitmore/travel-package-model-repo")
