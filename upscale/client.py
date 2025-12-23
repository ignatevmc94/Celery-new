import os

import requests

file_path = 'lama_300px.png'

# response = requests.post('http://127.0.0.1:5000/upscale', files={
# 'image': open('lama_300px.png', 'rb')}
#                          )
# print(response.status_code)
# print(response.text)

task_id = '13ada62e-0c54-48ce-af22-4b2b1bbff82f'

# with open(file_path, 'rb') as f:
#     files = {'image': f}
#     response = requests.post('http://127.0.0.1:5000/upscale')
#
#     print(response.status_code)
#     print(response.text)


# task_id = '35ebe3cd-0d33-4408-a481-18330b761e75'
#
#
# response = requests.get(f'http://127.0.0.1:5000/tasks/{task_id}')
# print(response.status_code)
# print(response.text)


# file = 'lama_300px.png'
#
response = requests.get(f'http://127.0.0.1:5000/processed/{task_id}')
print(response.status_code)

