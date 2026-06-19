# AI Backend Developer Assessment

## Project Overview

This project extracts PDF files and converts them into images. The system allows shapes/symbols to be represented as editable objects with custom properties such as name, tag, and description.

## Technologies Used

* Python
* FastAPI
* PyMuPDF
* Uvicorn

## Features

* Upload PDF files
* Convert PDF pages into images
* Create editable shape records
* Store shape properties
* Retrieve shape information through REST APIs

## API Endpoints

### GET /

Returns application status.

### POST /upload-pdf

Uploads a PDF and converts it into image files.

### POST /shape

Creates a new shape object.

### GET /shapes

Returns all stored shapes.

## Sample Shape

{
"name": "Shape-5",
"tag": "PV-1000",
"description": "Pressure Vessel"
}

## Run Project

pip install fastapi uvicorn pymupdf python-multipart

python -m uvicorn main:app --reload --port 8080
