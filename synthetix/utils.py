import os
import pathspec

def get_ignored_spec(root_dir: str):
    gitignore_path = os.path.join(root_dir, '.gitignore')
    if os.path.exists(gitignore_path):
        with open(gitignore_path, 'r') as f:
            spec = pathspec.PathSpec.from_lines('gitwildmatch', f)
        return spec
    return None

def is_ignored(path: str, spec: pathspec.PathSpec, root_dir: str):
    if spec is None:
        return False
    rel_path = os.path.relpath(path, root_dir)
    return spec.match_file(rel_path)

def list_project_files(root_dir: str):
    spec = get_ignored_spec(root_dir)
    files_list = []
    for root, dirs, files in os.walk(root_dir):
        # Filter directories in-place to avoid walking into ignored ones
        dirs[:] = [d for d in dirs if not is_ignored(os.path.join(root, d), spec, root_dir)]
        for file in files:
            full_path = os.path.join(root, file)
            if not is_ignored(full_path, spec, root_dir):
                files_list.append(os.path.relpath(full_path, root_dir))
    return files_list
