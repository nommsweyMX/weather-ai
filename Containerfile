# One image, two jobs:
#   default            serve the demo on :8080 (static files, no backend)
#   pipeline (Job)     python3 pipeline/build_season.py --out /data  -> refresh the demo data
# Runs as an arbitrary non-root UID, as OpenShift requires.
FROM registry.access.redhat.com/ubi9/python-312:latest

USER 0
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt && rm /tmp/requirements.txt
COPY pipeline/ /opt/app-root/src/pipeline/
COPY demo/ /opt/app-root/src/demo/
COPY deploy/serve.sh /opt/app-root/bin/serve.sh
RUN chmod +x /opt/app-root/bin/serve.sh && chown -R 1001:0 /opt/app-root/src && chmod -R g=u /opt/app-root/src
USER 1001

ENV DATA_DIR=/opt/app-root/src/demo/data PORT=8080
EXPOSE 8080
CMD ["/opt/app-root/bin/serve.sh"]
