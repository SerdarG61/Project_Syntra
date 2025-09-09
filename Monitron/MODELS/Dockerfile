FROM python:3.8-slim

WORKDIR /app

# Install required packages
RUN pip install --no-cache-dir backtesting pandas ta

# Copy the runner script into the container
COPY Model_Runner.py /app/Model_Runner.py

# Default command (can be overridden when running)
CMD ["python", "Model_Runner.py"]