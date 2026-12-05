# Introduction to Simulation in Python

A term project for Stochastic Modeling and Simulation. It uses Monte Carlo methods in Python. Results are written up as reproducible Quarto reports.

## Setup

Requires [uv](https://docs.astral.sh/uv/) and [Quarto](https://quarto.org/)
(with TinyTeX for PDF output: `quarto install tinytex`).

```bash
uv sync
```

## Rendering the reports

```bash
uv run quarto render part1/part1.qmd   
uv run quarto render part2/part2.qmd 
```

## Tools

- `numpy` – random number generation and math
- `pandas` – result tables and Excel export (`openpyxl`)
- `scipy.stats` – theoretical values to check the simulations against
- `matplotlib` – plots
- Quarto – turns the `.qmd` files into PDFs 

## Generative AI Usage Statement
Generative AI (Claude Opus 5.5) was used as a tool to help write the Python code
and draft parts of the report text. I chose the methods and scope of the analysis,
directed and reviewed all code and writing, verified the results, and made the
final decisions. I am responsible for all content in this report.

Model: Claude Opus 5.5
