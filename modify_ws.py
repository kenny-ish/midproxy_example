from mitmproxy import ctx
import binascii

def websocket_message(flow):

    if flow.type == "websocket" and flow.from_client is False:
        original_data = flow.content

        hex_data = binascii.hexlify(original_data).decode()

        search_str = "4745545f4541524e5f524553554c54"
        replace_str = "4745545f4541524e5f524553554c53"

        if search_str in hex_data:
            print("found")
            modified_hex = hex_data.replace(search_str, replace_str)


            modified_data = binascii.unhexlify(modified_hex.encode())

            flow.content = modified_data
            ctx.log.info("Modified WebSocket message")