
FROM python:3.12-slim

WORKDIR /app

# Update Debian packages and remove unnecessary cache
RUN apt-get update && \
    apt-get upgrade -y --no-install-recommends && \
    apt-get autoremove -y --no-install-recommends && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app1.py app2.py app3.py app4.py start.py ./

EXPOSE 5000 5001 5003 5004

CMD ["python", "start.py"]

