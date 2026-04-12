python -m backend.init_db
python -m backend.seed
python -m backend.app

## install frontend with Vite
. node -v
. npm -v 
. npm create vite@latest {folder name}
    Select a framework:
    │  React
    │
    ◇  Select a variant:
    │  JavaScript
    │
    ◇  Install with npm and start now?
    │  Yes
    │