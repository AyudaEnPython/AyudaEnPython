#!/usr/bin/env python3
import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from jinja2 import Environment, StrictUndefined

ROOT = Path(__file__).resolve().parent
README_DIR = ROOT / "_readme"
OUTPUT = ROOT / "README.md"

LOGO = README_DIR / "logo.txt"
MESSAGE = README_DIR / "saludar.py"
DESCRIPTION = README_DIR / "descripcion.txt"
REPOS = README_DIR / "repos.csv"
RULES = README_DIR / "reglas.md"

GITHUB_ORG = "AyudaEnPython"
DELIMITER = ";"

README_TEMPLATE = """\
![maintenance](https://img.shields.io/maintenance/yes/{{ year }})
[![{{ organization }} CI](https://github.com/{{ organization }}/{{ organization }}/actions/workflows/main.yml/badge.svg)](https://github.com/{{ organization }}/{{ organization }}/actions/workflows/main.yml)

{{ logo }}

## Descripción

{{ descripcion }}

```python
{{ mensaje }}
```

---

## Nuestros Repositorios

{% for repo in repos %}
- [{{ repo.name }}]({{ repo.url }}):
  {{ repo.description }}
{% endfor %}
> [!NOTE]
> Conforme se vayan agregando más repositorios, esta lista se irá actualizando.

---

## Reglas de la Comunidad

{{ reglas }}
"""

ENV = Environment(
    undefined=StrictUndefined,
    autoescape=False,
    keep_trailing_newline=True,
    trim_blocks=True,
    lstrip_blocks=True,
)
TEMPLATE = ENV.from_string(README_TEMPLATE)


@dataclass(frozen=True, slots=True)
class Repo:
    name: str
    description: str
    organization: str = GITHUB_ORG

    @property
    def url(self) -> str:
        return f"https://github.com/{self.organization}/{self.name}"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip()


def read_repos(path: Path, delimiter: str = DELIMITER) -> list[Repo]:
    with path.open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file, delimiter=delimiter)
        return [Repo(row["name"].strip(), row["description"].strip()) for row in reader]


def render_readme() -> str:
    return TEMPLATE.render(
        year=date.today().year,
        organization=GITHUB_ORG,
        logo=read_text(LOGO),
        mensaje=read_text(MESSAGE),
        descripcion=read_text(DESCRIPTION),
        reglas=read_text(RULES),
        repos=read_repos(REPOS),
    )


def main() -> None:
    OUTPUT.write_text(render_readme(), encoding="utf-8")
    print(f"README generated: {OUTPUT}")


if __name__ == "__main__":
    main()
