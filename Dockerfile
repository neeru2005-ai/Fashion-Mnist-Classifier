#This sets up the container with python 3.11 installed
FROM python:3.11-slim

#this sets the /app directory as the working directory for any RUN,CMD,ENTERPOINT,or COPY instruction that follow
WORKDIR /app

#This copies everything in your current directory to the /app directory in the container
COPY . /app

#This runs pip install for all the package listed in your requriements.txt file
RUN pip install -r requirements.txt

#this tells the Docker to listen as port 8501 at runtime ,port as is the standard port for HTTP
EXPOSE 8501

#This command create a streamlit directory in the home directory at the container
#RUN mkdir ~/.streamlit

#this copies streamlit configuration file into the .streamlit directory you just creates
#RUN cp config.toml ~/.streamlit/config.toml

#Similar to the previous step this copies your stremlit credential file into the .streamlit directory
#RUN cp credential.toml ~/.streamlit/credentials.toml

#this sets the default command for the container to run the app with streamlit
ENTRYPOINT ["streamlit","run"]

#this command tells streamlit to run your app.py script when the container starts
CMD ["Fashion_Mnist.py"]