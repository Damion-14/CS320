# project: p3
# submitter: dhuppert
# partner: none
# hours: 15
from collections import deque
from graphviz import Digraph
import pandas
from urllib.parse import urlparse
import time
from IPython.display import display, Image
import os 
import requests

from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium import webdriver

class Parent:
    def __init__(self):
        pass
        
    def twice(self):
        self.message()
        self.message()
        
    def message(self):
        print("parent says hi")
        
class Child(Parent):
    
    def message(self):
        print("child says hi")

class GraphSearcher:
    def __init__(self):
        self.visited = set()
        self.order = []

    def visit_and_get_children(self, node):
        """ Record the node value in self.order, and return its children
        param: node
        return: children of the given node
        """
        raise Exception("must be overridden in sub classes -- don't change me here!")

    def dfs_search(self, node):
        self.visited.clear()
        self.order.clear()
        
        self.dfs_visit(node)
        # 1. clear out visited set and order list
        # 2. start recursive search by calling dfs_visit

    def dfs_visit(self, node):
        if node in self.visited:
            return
        self.visited.add(node)
        children = self.visit_and_get_children(node)
        for child in children:
            
            self.dfs_visit(child)
        # 1. if this node has already been visited, just `return` (no value necessary)
        # 2. mark node as visited by adding it to the set
        # 3. call self.visit_and_get_children(node) to get the children
        # 4. in a loop, call dfs_visit on each of the children  
        
    def bfs_search(self, node):
        to_visit = deque([node])
        added = {node} # Why use a set to keep track of visited nodes?

        while len(to_visit) > 0: 
            curr_node = to_visit.popleft()
            
            children = self.visit_and_get_children(curr_node)
            for child in children:
                if not (child in added):
                    to_visit.append(child)
                    added.add(child)
            
            
    
class MatrixSearcher(GraphSearcher):
    def __init__(self, df):
        super().__init__() # call constructor method of parent class
        self.df = df
        

    def visit_and_get_children(self, node):
        # TODO: Record the node value in self.order
        self.order.append(node)
        children = []
        # TODO: use `self.df` to determine what children the node has and append them
        for child, val in self.df.loc[node].items():
            if val == 1:
                children.append(child)
        return children
    
import os

class FileSearcher(GraphSearcher):
    def __init__(self):
        super().__init__()
        self.to_visit = []
    def visit_and_get_children(self, node):
        # visit the file to record its value
        with open(os.path.join('file_nodes', node), 'r') as f:
            value = f.read().strip().split('\n')
            self.order.append(value[0])
            #print(value[0])
            return value[1].split(',')
    def concat_order(self):
        # concatenate the values in self.order to a string
        return ''.join(self.order)

class WebSearcher(GraphSearcher):
    
    def __init__(self, driver):
        super().__init__()
        self.tables = []
        self.driver = driver
        self.df = []
   
    def visit_and_get_children(self, url):
        self.order.append(url)
        self.driver.get(url)
        links = []
        x = pandas.read_html(self.driver.page_source)[0]
        
        #print(self.driver.page_source)
        a = self.driver.find_elements("tag name", "a")
        for i in a: 
            links.append(i.get_attribute('href'))
        self.df.append(x)
        
        return links
        
    
    def table(self):
        df_list = self.df
        
        return pandas.concat(df_list, ignore_index=True)

def show_screen(driver):
    driver.save_screenshot("out.png")
    display(Image("out.png"))
def reveal_secrets(driver, url, travellog):
    
    # generate a password from the "clues" column of the travellog DataFrame. For example, if travellog is the big DataFrame built after doing BFS (as shown earlier), the password will start with "17138..."
    password = ''
    for row in travellog['clue']:
        password += str(row) 
    
    # visit url with the driver
    driver.get(url)
    # automate typing the password in the box and clicking "GO"
    text = driver.find_element("id", "password")
    button = driver.find_element("id", "attempt-button")
    
    # TODO: send the password (plain text just for example purposes)
    text.send_keys(password)
    

    # TODO: click the button
    button.click()
    
    # wait until the pages is loaded (perhaps with time.sleep)
    time.sleep(.5)
    # click the "View Location" button and wait until the result finishes loading
    button = driver.find_element("id", "locationBtn")
    button.click()
    # save the image that appears to a file named 'Current_Location.jpg' (use the requests module to do the download, once you get the URL from selenium)
    time.sleep(1)
    
    
    location = driver.find_element('id', 'location')
    
    
    ###############
    image = driver.find_element('id', 'image')
    image_url = (image.get_attribute('src'))
    
    picture = requests.get(image_url)
    with open("Current_Location.jpg", "wb") as f:
            f.write(picture.content)
    ###############
    
    print('FINISHED')
    return (location.text)
    # return the current location that appears on the page (should be "BASCOM HALL")