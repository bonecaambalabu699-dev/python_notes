import os
os.system('cls')
class FileHandler:
    def __init__(self, mode,file_path,content=None):
        try:
            if mode not in ['r', 'w', 'a', 'x', 'r+', 'w+', 'a+','x+']:
                raise ValueError(f"Invalid mode '{mode}'")
            elif mode in ['x', 'x+'] and os.path.exists(file_path):
                raise FileExistsError(f"File '{file_path}' already exists")
            elif not os.path.exists(file_path):
                if mode in ['w', 'a', 'x', 'w+', 'a+','x+']:
                    self.file_path = file_path
                    self.mode = mode
                    self.content = content
                else:
                    print(f"{self.file_path} DOES NOT EXIST")
            else:
                self.file_path = file_path
                self.mode = mode
                self.content = content
        except Exception as e:
            exit()
        
    sets_of_modes = {
        'r': self.file_path.read(),
        'w': self.file_path.write(self.content),
        'a': self.file_path.append(self.content),
        'x': self.file_path.write(self.content),
        'r+': self.file_path.read_write(self.content),
        'w+': self.file_path.write_read(self.content),
        'a+': self.file_path.append_read(self.content),
        'x+': self.file_path.write(self.content),
    }

    def file_opeartion(self):
        try:   
            with open(self.file_path, self.mode) as file:
                if i in self.sets_of_modes:
                    return self.sets_of_modes[i]

