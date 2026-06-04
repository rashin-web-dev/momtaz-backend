import ftplib 
import io 
import os 
import re 
import urllib.parse 
from django.conf import settings 
from django.core.exceptions import ImproperlyConfigured 
from django.core.files.base import File 
from django.core.files.storage import Storage 
from django.utils.deconstruct import deconstructible 
from storages import setting  # Assuming you have a storages.py file for settings 
class FTPStorageException(Exception): 
    pass 
@deconstructible 
class FTPStorage(Storage): 
    """FTP Storage class for Django pluggable storage system.""" 

    def __init__( 
        self, 
        location="ftp://rashin@media.momtaz-academy.ir:882807Rr@https://media.momtaz-academy.ir/:21/:/", 
        base_url=None, 
        encoding=None, 
        protocol="ftp",  # Change to "sftp" for Secure FTP 
    ): 
        location = location or setting("FTP_STORAGE_LOCATION") 
        if location is None: 
            raise ImproperlyConfigured( 
                "You must set a location at " 
                "instanciation or at " 
                " settings.FTP_STORAGE_LOCATION'." 
            ) 
    
        self.location = location 
        self.protocol = protocol 
        self.encoding = encoding or setting("FTP_STORAGE_ENCODING") or "latin-1" 
        base_url = base_url or setting("BASE_URL") or settings.MEDIA_URL 
        self._config = self._decode_location(location) 
        self._base_url = base_url 
        self._connection = None 

    def _decode_location(self, location): 
        """Decodes the location string into a dictionary with FTP settings.""" 
        parsed_url = urllib.parse.urlparse(location) 
        port = '21'
        if parsed_url.scheme not in ("ftp", "sftp"): 
            raise FTPStorageException("Invalid scheme. Only 'ftp' or 'sftp' allowed.") 
    
        user, password = re.match(r"([^@]*)@(.*)", parsed_url.netloc).groups() 
        host = re.match(r"([^:]*):?(.*)", password).groups() 
        # port = int(port) if port else 21  # Default FTP port 
        if port is None:  # Handle missing port 
            port = 21  # Use default FTP port 
        else: 
            port = int(port)
        path = parsed_url.path.strip("/") 
    
        return { 
            "protocol": parsed_url.scheme, 
            "user": user, 
            "password": password, 
            "host": host, 
            "port": port, 
            "path": path, 
        } 
    
    def _get_connection(self): 
        """Connects to the FTP server and returns the connection object.""" 
        if not self._connection: 
            if self.protocol == "ftp": 
                self._connection = ftplib.FTP(self._config["host"], self._config["user"], self._config["password"]) 
            elif self.protocol == "sftp": 
                import paramiko  # Import paramiko only if SFTP is used 
    
                transport = paramiko.Transport((self._config["host"], self._config["port"])) 
                transport.connect(username=self._config["user"], password=self._config["password"]) 
                self._connection = paramiko.SFTPClient.from_transport(transport) 
            else: 
                raise FTPStorageException("Invalid protocol. Use 'ftp' or 'sftp'.") 
    
        return self._connection 
    
    def _close_connection(self): 
        """Closes the FTP connection if it's open.""" 
        if self._connection: 
            try: 
                if self.protocol == "ftp": 
                    self._connection.quit() 
                elif self.protocol == "sftp": 
                    self._connection.close() 
            except Exception as e: 
                # Handle any errors gracefully, but don't crash the application 
                pass 
            finally: 
                self._connection = None 
    
    def _save(self, name, content): 
        """Saves a file to the FTP server.""" 
        connection = self._get_connection() 
        try: 
            # Handle FTP and SFTP differently 
            if self.protocol == "ftp": 
                # Ensure the directory exists 
                os.makedirs(os.path.join(self._config["path"], os.path.dirname(name)), exist_ok=True) 
                # Create the file in binary mode 
                connection.storbinary(f"STOR {name}", content) 
            elif self.protocol == "sftp": 
                connection.putfo(content, os.path.join(self._config["path"], name)) 
            else: 
                raise FTPStorageException("Invalid protocol. Use 'ftp' or 'sftp'.") 
        except Exception as e: 
            raise FTPStorageException(f"Error saving file to FTP server: {e}") 
        finally: 
            self._close_connection() 
    
        return name 
    
    def delete(self, name): 
        """Deletes a file from the FTP server.""" 
        connection = self._get_connection() 
        try: 
            # Handle FTP and SFTP differently 
            if self.protocol == "ftp": 
                connection.delete(os.path.join(self._config["path"], name)) 
            elif self.protocol == "sftp": 
                connection.remove(os.path.join(self._config["path"], name)) 
            else: 
                raise FTPStorageException("Invalid protocol. Use 'ftp' or 'sftp'.") 
        except Exception as e: 
            raise FTPStorageException(f"Error deleting file from FTP server: {e}") 
        finally: 
            self._close_connection() 
    
    def exists(self, name): 
        """Checks if a file exists on the FTP server.""" 
        connection = self._get_connection() 
        try: 
            # Handle FTP and SFTP differently 
            if self.protocol == "ftp": 
                try: 
                    connection.size(os.path.join(self._config["path"], name)) 
                    return True 
                except ftplib.error_perm as e: 
                    if e.args[0] == 550: 
                        return False 
                    raise FTPStorageException(f"Error checking file existence: {e}") 
            elif self.protocol == "sftp": 
                try: 
                    connection.stat(os.path.join(self._config["path"], name)) 
                    return True 
                except FileNotFoundError: 
                    return False 
            else: 
                raise FTPStorageException("Invalid protocol. Use 'ftp' or 'sftp'.") 
        finally: 
            self._close_connection() 
    
    def listdir(self, path): 
        """Lists the directory contents on the FTP server.""" 
        connection = self._get_connection() 
        try: 
            # Handle FTP and SFTP differently 
            if self.protocol == "ftp": 
                files = [] 
                dirs = [] 
                for item in connection.nlst(os.path.join(self._config["path"], path)): 
                    if os.path.isdir(os.path.join(self._config["path"], path, item)): 
                        dirs.append(item) 
                    else: 
                        files.append(item) 
                return dirs, files 
            elif self.protocol == "sftp": 
                items = connection.listdir(os.path.join(self._config["path"], path)) 
                return items, [] 
            else: 
                raise FTPStorageException("Invalid protocol. Use 'ftp' or 'sftp'.") 
        except Exception as e: 
            raise FTPStorageException(f"Error listing directory contents: {e}") 
        finally: 
            self._close_connection() 
    
    def url(self, name): 
        """Returns the public URL for a file on the FTP server.""" 
        return urllib.parse.urljoin(self._base_url, name) 
    
    def path(self, name): 
        """Returns the full path to a file on the FTP server.""" 
        return os.path.join(self._config["path"], name) 
    
    def size(self, name): 
        """Returns the size of a file on the FTP server.""" 
        connection = self._get_connection() 
        try: 
            # Handle FTP and SFTP differently 
            if self.protocol == "ftp": 
                return connection.size(os.path.join(self._config["path"], name)) 
            elif self.protocol == "sftp": 
                return connection.stat(os.path.join(self._config["path"], name)).st_size 
            else: 
                raise FTPStorageException("Invalid protocol. Use 'ftp' or 'sftp'.") 
        except Exception as e: 
            raise FTPStorageException(f"Error getting file size: {e}") 
        finally: 
            self._close_connection() 
    
    def modified_time(self, name): 
        """Returns the last modified time of a file on the FTP server.""" 
        connection = self._get_connection() 
        try: 
            # Handle FTP and SFTP differently 
            if self.protocol == "ftp": 
                return connection.sendcmd(f"MDTM {os.path.join(self._config['path'], name)}") 
            elif self.protocol == "sftp": 
                return connection.stat(os.path.join(self._config["path"], name)).st_mtime 
            else: 
                raise FTPStorageException("Invalid protocol. Use 'ftp' or 'sftp'.") 
        except Exception as e: 
            raise FTPStorageException(f"Error getting file modified time: {e}") 
        finally: 
            self._close_connection() 
    
    def open(self, name, mode="rb"): 
        """Opens a file on the FTP server.""" 
        connection = self._get_connection() 
        try: 
            if self.protocol == "ftp": 
                file_data = io.BytesIO() 
                connection.retrbinary(f"RETR {os.path.join(self._config['path'], name)}", file_data.write) 
                file_data.seek(0) 
                return File(file_data, name=name, mode=mode) 
            elif self.protocol == "sftp": 
                file_data = connection.open(os.path.join(self._config["path"], name), mode) 
                return File(file_data, name=name, mode=mode) 
            else: 
                raise FTPStorageException("Invalid protocol. Use 'ftp' or 'sftp'.") 
        except Exception as e: 
            raise FTPStorageException(f"Error opening file: {e}") 
        finally: 
            self._close_connection() 