"""
Network utility functions
"""

import requests
from typing import Optional, Dict


def make_request(url: str, method: str = 'GET', 
                headers: Optional[Dict] = None,
                params: Optional[Dict] = None,
                timeout: int = 10) -> Optional[requests.Response]:
    """
    Make HTTP request with error handling
    
    Args:
        url: Target URL
        method: HTTP method
        headers: Request headers
        params: Query parameters
        timeout: Request timeout
        
    Returns:
        Response object or None on error
    """
    try:
        response = requests.request(
            method=method,
            url=url,
            headers=headers,
            params=params,
            timeout=timeout
        )
        return response
    except requests.exceptions.Timeout:
        return None
    except requests.exceptions.RequestException:
        return None


def is_reachable(ip: str, port: int = 80, timeout: int = 3) -> bool:
    """Check if IP:port is reachable"""
    import socket
    
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((ip, port))
        sock.close()
        return result == 0
    except:
        return False