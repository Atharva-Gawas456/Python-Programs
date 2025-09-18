# -*- coding: utf-8 -*-
"""
Created on Fri Aug 29 22:37:04 2025

@author: Atharva
"""

from flask import Flask
app = Flask(__name__)

@app.route('/')
def index():
    return "Hello World"

if __name__ == "__main__":
    app.run(debug = True)