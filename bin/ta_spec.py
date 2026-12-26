"""API description of this add-on, read by ta_core."""
ADDON = "TA-passbolt_for_splunk"
ROOT = "ta_passbolt_for_splunk"
STREAMS = {'passbolt_s3': {'sourcetype': 'passbolt:action',
                 's3_endpoint': '',
                 'spec': {'handler': 's3', 'format': 'text', 'time': ''}}}
