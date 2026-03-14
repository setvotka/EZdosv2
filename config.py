# config.py
class Config:
    target_ip = "127.0.0.1"
    target_port = 80
    target_url = "http://localhost"
    
    @staticmethod
    def set_target(ip, port, url):
        Config.target_ip = ip
        Config.target_port = port
        Config.target_url = url
    
    @staticmethod
    def get_target():
        return {
            'ip': Config.target_ip,
            'port': Config.target_port,
            'url': Config.target_url
        }