FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN groupadd --system --gid 10001 app \
    && useradd --system --uid 10001 --gid app --create-home app \
    && install -d --owner=app --group=app /app/local-data/uploads

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

ARG INSTALL_BONUS=false
COPY requirements-bonus.txt .
RUN if [ "$INSTALL_BONUS" = "true" ]; then pip install --no-cache-dir -r requirements-bonus.txt; fi

COPY --chown=app:app app ./app

USER app

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "--access-logfile", "-", "--error-logfile", "-", "app:create_app()"]
