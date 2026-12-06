#!/usr/bin/env python3
"""Create a content-only DM destination URL; does not send, track, or prove follow status."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlencode

data=json.loads((Path(__file__).resolve().parents[1]/'web/content.json').read_text())
parser=argparse.ArgumentParser(description=__doc__)
for field in ['resource','post','keyword','campaign']:
    parser.add_argument('--'+field,required=True)
args=parser.parse_args()
for value in vars(args).values():
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,63}',value):
        parser.error('Use non-personal lowercase content slugs, 1–64 characters.')
resource=next((x for x in data['resources'] if x['id']==args.resource and x['state']=='published'),None)
if resource is None:
    parser.error('Resource is not published; no live destination can be created.')
query=urlencode({'resource':resource['id'],'version':resource['version'],'post':args.post,'keyword':args.keyword,'utm_source':'instagram','utm_medium':'dm','utm_campaign':args.campaign,'utm_content':args.post})
print(data['siteUrl'].rstrip('/')+'/receive/?'+query)
