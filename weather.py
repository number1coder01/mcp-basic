from mcp.server.fastmcp import FastMCP

#mcp = FastMCP("Weather", host="127.0.0.1", port=8000)
mcp = FastMCP("Weather")

@mcp.tool()
async def get_weather(location:str)->str:
    """Get the weather location."""
    return "It's always smoggy in Delhi during November"

if __name__=="__main__": #Python's entry-point mechanism
    mcp.run(transport="streamable-http") 
#this makes it run as an API itself at some port

#In simple terms: name == main wali line -> 
# This condition says, "Start the server only when this file
# is executed directly, not when it is imported."