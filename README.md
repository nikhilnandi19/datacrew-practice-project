# Datacrew Practice Project

This repository documents my beginner-level data science internship practice work.

## Overview

The project covers basic hands-on work with:

- Pandas
- Flask APIs
- Postman
- Streamlit
- Databricks
- SQL
- Basic finance valuation analysis

## Project Workflow

### Part 1: Pandas

Loaded and explored a student performance dataset using Pandas. Practiced basic data inspection, grouping, filtering, summary statistics, and exporting cleaned outputs.

### Part 2: Flask API

Created a simple Flask API that served dataset information through endpoints. Practiced returning JSON responses and building API routes.

### Part 3: Postman

Tested Flask API endpoints using Postman. Practiced GET requests, API responses, collections, and simple endpoint validation.

### Part 4: Streamlit

Built a simple dashboard using Streamlit to display dataset summaries, charts, and filters.

### Part 5: Streamlit + Flask API

Modified the Streamlit dashboard so that Streamlit acted as the frontend and Flask acted as the backend API. Streamlit called Flask endpoints instead of directly reading the dataset.

### Part 6: Databricks Finance Valuation Project

Used Databricks to analyze an S&P 500 financials dataset. Built a simplified relative valuation model using metrics such as:

- P/E ratio
- Price/Sales
- Price/Book
- Market Cap / EBITDA
- Sector median P/E
- Implied price based on sector median P/E
- Implied upside/downside percentage

Created a Databricks dashboard to summarize valuation outputs using KPI cards, charts, ranking tables, and filters.

## Folder Structure

```text
data/
  Raw CSV datasets

notebooks/
  Jupyter and Databricks notebook exports

src/
  Python source files for Flask and Streamlit

docs/
  Notes and documentation

screenshots/
  Screenshots of dashboards, notebooks, and outputs