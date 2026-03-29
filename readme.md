# Setup

Use conda to setup the python environment.

```bash
conda create -p venv python=3.10
```

```bash
conda init
```

Activate venv:
```bash
conda activate venv
```

Install the dependences from requirements.txt
```bash
pip install -r requirements.txt
```

# Environment

Create .env file and add the **GOOGLE_API_KEY**

# Development

## Database
Create the file sql.py and add the student database and insert some data in it

### Initialize the database
```bash
python3 sql.py
```

## Application
Will use streamlit to create an application that takes as input questions from the user and translate them to sql queries using google genapi.

### Run the apllication
```bash
streamlit run app.py
```

