FROM python:3.12.8
WORKDIR /app
RUN pip install --upgrade pip
RUN pip install streamlit
COPY sss.py mydatabase.db /app/
CMD [ "streamlit","run","sss.py" ]
