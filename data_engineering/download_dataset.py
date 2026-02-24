import kagglehub
import os
import shutil

datasetdir = os.path.join(os.path.dirname(__file__), "..", "datasets")
if not os.path.exists(datasetdir):
    os.makedirs(datasetdir)

path = kagglehub.dataset_download("annnnguyen/metr-la-dataset")
shutil.copytree(path, datasetdir, dirs_exist_ok=True)
print(f"Dataset downloaded to: {datasetdir}")