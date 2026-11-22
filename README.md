# Introduction to Simulation in Python

A term project for OR 542 (Stochastic Modeling and Simulation). It uses Monte Carlo methods in Python. Results are written up as reproducible Quarto reports.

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
Generative AI was used solely to assist with text generation and code development. All substantive problem-solving, critical thinking, learning, and technical decisions were my own. In this capacity, GenAI functioned primarily as a tool to accelerate implementation, translating my ideas, reasoning, and intent into written explanations and executable code.

Model: Claude Opus 5.5
