ARG BUILD_FROM
FROM ${BUILD_FROM}

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 \
    MATHEWELT_DATA=/data MATHEWELT_FRONTEND=/app/frontend TZ=Europe/Berlin

WORKDIR /app
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY backend/mathewelt /app/mathewelt
COPY frontend /app/frontend
COPY run.sh /run.sh
RUN chmod a+x /run.sh

CMD ["/run.sh"]
