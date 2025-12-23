import pytest
import io
from upscale.main import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_upload_image_no_file(client):
    """Тест: загрузка без файла."""
    response = client.post('/upscale')
    assert response.status_code == 400
    assert b'No image' in response.data


def test_upload_image_empty_filename(client):
    """Тест: файл с пустым именем."""
    data = {'image': (io.BytesIO(b''), '')}
    response = client.post('/upscale', data=data, content_type='multipart/form-data')
    assert response.status_code == 400
    assert b'No selected files' in response.data


def test_get_task_status_pending(client):
    """Тест: статус задачи в состоянии PENDING."""
    task_id = 'nonexistent-task-id'
    response = client.get(f'/tasks/{task_id}')
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['task_id'] == task_id
    assert json_data['status'] == 'PENDING'


def test_get_processed_file_not_ready(client):
    """Тест: доступ к результату до завершения задачи."""
    task_id = 'nonexistent-task-id'
    response = client.get(f'/processed/{task_id}')
    assert response.status_code == 404
    json_data = response.get_json()
    assert json_data['error'] == 'Task not ready'

