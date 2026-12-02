import tempfile
import unittest
from pathlib import Path
from app import create_app

class TaskTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.client = create_app(Path(self.temp.name)/'test.db').test_client()

    def test_home(self):
        self.assertEqual(self.client.get('/').status_code, 200)

    def test_lifecycle(self):
        response = self.client.post('/api/tasks', json={'title':'Learn SQL','priority':'High'})
        self.assertEqual(response.status_code, 201)
        task = response.json
        self.assertEqual(len(self.client.get('/api/tasks').json), 1)
        url = f"/api/tasks/{task['id']}"
        self.assertEqual(self.client.patch(url,json={'done':True}).json['done'],1)
        self.assertEqual(self.client.delete(url).status_code,204)
        self.assertEqual(self.client.get('/api/tasks').json,[])

    def test_validation(self):
        for payload in ({'title':''}, {'title':'OK','priority':'Invalid'}, [], {'title':123}):
            self.assertEqual(self.client.post('/api/tasks',json=payload).status_code,400)
        self.assertEqual(self.client.patch('/api/tasks/1',json={'done':'yes'}).status_code,400)

    def test_missing_task(self):
        self.assertEqual(self.client.delete('/api/tasks/999').status_code,404)
        self.assertEqual(self.client.patch('/api/tasks/999',json={'done':True}).status_code,404)
