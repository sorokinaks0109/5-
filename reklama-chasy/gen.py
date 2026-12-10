import os,sys,urllib.request,fal_client
os.environ.setdefault("FAL_KEY","proxy-injected")
def edit(prompt,refs,out,size="portrait_16_9"):
    r=fal_client.subscribe("openai/gpt-image-2.6/flare/edit",arguments={"prompt":prompt,
      "image_urls":[fal_client.upload_file(x) for x in refs],"image_size":size,"quality":"medium","num_images":1,"output_format":"png"})
    urllib.request.urlretrieve(r["images"][0]["url"],out);print(out,"ok",flush=True)
if __name__=="__main__":
    import json;a=json.load(open(sys.argv[1]));edit(a["p"],a["refs"],a["out"])
