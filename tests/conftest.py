import pytest
from main import app

@pytest.fixture
def client():
    """配置测试客户端，开启测试模式"""
    app.config['TESTING'] = True

    with app.test_client() as clinet:
        yield client