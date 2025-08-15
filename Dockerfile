# Step 1 Choose base image for our flask-app (OS)
FROM python:3.7

# Step 2 Set working dir in our container

WORKDIR /app

# Step 3 copy all file from host machine to conatiner

COPY . .

# Step 4 install requirements.txt

RUN pip install -r requirements.txt

# Set entrypoint to sun our application

ENTRYPOINT ["python" , "run.py"]
