import io

from flask import Flask, request, jsonify, send_file

from celery import Celery
from celery.result import AsyncResult
from upscale.upscaling import Upscaler

app_name = 'app'

app = Flask(app_name)
upscaler = Upscaler()


celery_app = Celery(
    'tasks',
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0",
)

@celery_app.task
def upscale_task(image_bytes: bytes):
    result_bytes = upscaler.upscale_from_bytes(image_bytes)
    return result_bytes


@app.route('/upscale', methods=['POST'])
def upload_image():
    if 'image' not in request.files:
        return jsonify({'error': 'No image'}), 400
    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': 'No selected files'}), 400
    image_bytes = file.read()
    task = upscale_task.delay(image_bytes)
    return jsonify({'task_id': task.id}), 202


@app.route('/tasks/<task_id>', methods=['GET'])
def get_task_status(task_id):
    task = AsyncResult(task_id, app=celery_app)
    response = {'task_id': task_id, 'status': task.state}
    if task.state == 'SUCCESS':
        response['file_url'] = f'/processed/{task_id}'
    elif task.state == 'FAILURE':
        response['error'] = str(task.info)
    return jsonify(response)


@app.route('/processed/<task_id>', methods=['GET'])
def get_processed_file(task_id):
    task = AsyncResult(task_id, app=celery_app)
    if task.state != 'SUCCESS':
        return jsonify({'error': 'Task not ready', 'status': task.state}), 404
    return send_file(io.BytesIO(task.result), mimetype='image/png')




if __name__ == '__main__':
    app.run()