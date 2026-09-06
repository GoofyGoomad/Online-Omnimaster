FROM python:3-slim

RUN mkdir /online-omnimaster/
WORKDIR /online-omnimaster/

# Prevents Python from writing pyc files to disk
ENV PYTHONDONTWRITEBYTECODE=1
#Prevents Python from buffering stdout and stderr
ENV PYTHONUNBUFFERED=1 

COPY . /online-omnimaster/
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

#RUN cd Online-Omnimaster/Online-Omnimaster && daphne Online_Omnimaster.asgi:application
EXPOSE 8000

CMD ["daphne", "Online_Omnimaster.asgi:application", "--bind", "0.0.0.0"]
#CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]