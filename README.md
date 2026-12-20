
# Personal Portfolio

My personal portfolio website showcasing my professional experience, technical skills, projects and certifications.

**Live website:** [ayaanahmad.pages.dev](https://ayaanahmad.pages.dev/)

## Technologies

- FastAPI
- Python
- Jinja2
- HTML, CSS & JavaScript
- GitHub Actions
- Cloudflare Pages

## Running Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the development server:

```bash
uvicorn main:app --reload
```

## Build

Generate the static website:

```bash
python build.py
```

The generated website is stored in the `dist/` directory.

## CI/CD

GitHub Actions validates the Python code then it builds the website and verifies the required static assets!

Cloudflare Pages automatically builds and deploys the website whenever changes are pushed to the `main` branch.

## Author

Ayaan Ahmad
