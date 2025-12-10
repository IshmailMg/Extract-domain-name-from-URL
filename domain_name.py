def domain_name(url):
    # remove protocol from the url
    url = url.replace("http://", "")
    url = url.replace("https://", "")
    url = url.replace("ftp://", "")

    # remove "www."
    if url.startswith("www."):
        url = url[4:]

    return url.split(".")[0]