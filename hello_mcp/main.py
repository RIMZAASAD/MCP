# from mcp.server.fastmcp import  FastMCP #FastMCP se MCP server bana
# mcp=FastMCP(name="hello_mcp",stateless_http=True)#stateless_http=True se REST style ban gaya
# #Transport
# mcp_app=mcp.streamable_http_app()#streamable_http_app() se HTTP API ban gayi

from mcp.server.fastmcp import FastMCP
mcp=FastMCP(name="hello_mcp",stateless_http=True)
@mcp.tool()
def search_online(query:str)->str:
        return f"Searching online for{query}"

async def web_serch_online(city:str)->str:
    #implement search online logic here
    return f"Today  {city} is sunny"
mcp_app=mcp.streamable_http_app()