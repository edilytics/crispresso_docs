import urllib.request
import json

def download_and_parse_args_json(json_url='https://raw.githubusercontent.com/pinellolab/CRISPResso2/master/CRISPResso2/args.json', json_file_name='args.json'):
    with urllib.request.urlopen(json_url) as fh:
        response = fh.read().decode('utf-8')
        return json.loads(response)

    

if __name__ == '__main__':

    print(download_and_parse_args_json())
   