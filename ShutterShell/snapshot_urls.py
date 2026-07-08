"""Snapshot URL patterns for various camera brands"""

# Dictionary mapping camera brands to their snapshot URL patterns
SNAPSHOT_URLS = {
    'hikvision': [
        '/ISAPI/Streaming/channels/{channel}01/picture',
        '/ISAPI/Streaming/channels/{channel}01/picture?videoStreamType=1',
        '/ISAPI/Streaming/channels/{channel}01/picture?videoStreamType=2',
        '/doc/picture',
        '/doc/picture?channel={channel}',
    ],
    'dahua': [
        '/cgi-bin/snapshot.cgi?channel={channel}',
        '/cgi-bin/snapshot.cgi?channel={channel}&subtype=0',
        '/cgi-bin/currentpic.jpg?channel={channel}',
        '/cgi-bin/snapshot.cgi?channel={channel}&subtype=1',
        '/tmpfs/snap.jpg',
    ],
    'uniview': [
        '/cgi-bin/snapshot.cgi',
        '/cgi-bin/snapshot.cgi?channel=1',
        '/cgi-bin/configManager.cgi?action=getConfig&name=Version',
    ],
    'axis': [
        '/axis-cgi/snapshot.cgi',
        '/axis-cgi/snapshot.cgi?camera=1',
        '/axis-cgi/snapshot.cgi?resolution=1920x1080',
        '/axis-cgi/applic/snapshot.cgi',
    ],
    'sony': [
        '/image.cgi',
        '/image.cgi?channel=1',
        '/cgi-bin/image.cgi',
        '/image/snapshot.cgi',
    ],
    'panasonic': [
        '/SnapshotJPEG',
        '/SnapshotJPEG?Channel=1',
        '/cgi-bin/viewer.cgi',
        '/Snapshot',
    ],
    'samsung': [
        '/cgi-bin/snapshot.cgi',
        '/cgi-bin/snapshot.cgi?channel=1',
        '/image.jpg',
    ],
    'foscam': [
        '/snapshot.cgi',
        '/snapshot.cgi?usr=admin&pwd=admin123',
        '/cgi-bin/snapshot.cgi',
    ],
    'vivotek': [
        '/cgi-bin/viewer.cgi',
        '/cgi-bin/snapshot.cgi',
        '/image.jpg',
    ],
    'reolink': [
        '/cgi-bin/api.cgi',
        '/cgi-bin/snapshot.cgi',
    ],
    'amcrest': [
        '/cgi-bin/snapshot.cgi',
        '/cgi-bin/snapshot.cgi?channel=1',
    ],
    'dlink-dcs': [
        '/cgi-bin/snapshot.cgi',
        '/image/jpeg.cgi',
    ],
    'geovision': [
        '/snapshot.jpg',
        '/snapshot',
    ],
    'netwave': [
        '/snapshot.jpg',
        '/snapshot',
    ],
    'reecam': [
        '/snapshot.jpg',
        '/snapshot',
    ],
    'instar': [
        '/tmp/snap.jpg',
        '/snapshot.jpg',
    ],
    'avtech': [
        '/cgi-bin/snapshot.cgi',
        '/snapshot.jpg',
    ],
    'xiongmai': [
        '/snapshot.jpg',
        '/cgi-bin/snapshot.cgi',
    ],
    'generic': [
        '/snapshot.jpg',
        '/snapshot',
        '/snapshot.jpg?channel=1',
        '/cgi-bin/snapshot.cgi',
        '/cgi-bin/snapshot.cgi?channel=1',
        '/cgi-bin/currentpic.jpg',
        '/image.jpg',
        '/live/image.jpg',
        '/camera.jpg',
        '/picture.jpg',
        '/snap.jpg',
        '/img/snapshot.jpg',
        '/onvif/snapshot',
        '/onvif-http/snapshot',
        '/video.jpg',
        '/live.jpg',
        '/stream.jpg',
    ],
}


def get_snapshot_urls(product, channel=1):
    """Get snapshot URLs for a specific product and channel"""
    urls = []

    # Get product-specific URLs
    if product.lower() in SNAPSHOT_URLS:
        urls.extend(SNAPSHOT_URLS[product.lower()])

    # Always add generic URLs
    urls.extend(SNAPSHOT_URLS['generic'])

    # Format channel number in URLs
    formatted_urls = []
    for url in urls:
        formatted_url = url.replace('{channel}', str(channel))
        formatted_urls.append(formatted_url)

    return formatted_urls


def get_all_snapshot_urls():
    """Get all unique snapshot URLs"""
    all_urls = set()
    for product_urls in SNAPSHOT_URLS.values():
        all_urls.update(product_urls)
    return list(all_urls)
