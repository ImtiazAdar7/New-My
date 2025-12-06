# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

import os
import sys
sys.path.insert(0, os.path.abspath('../../'))


project = 'BusManagementSystem'
copyright = '2025, CSE327Group7ImtiazNahidSomoyFhyas'
author = 'CSE327Group7ImtiazNahidSomoyFhyas'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration


extensions = [
    'sphinx.ext.autodoc',        # Automatically document modules
    'sphinx.ext.napoleon',       # For Google-style or NumPy-style docstrings
    'sphinx_autodoc_typehints',  # Show type hints
]
templates_path = ['_templates']
exclude_patterns = []



# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']

release = '1.0.0'
version = '1.0'
extensions.append('sphinx.ext.autosummary')
autosummary_generate = True

extensions.append('sphinx.ext.viewcode')

source_encoding = 'utf-8-sig'

exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']
