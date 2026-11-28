from mcp.server.fastmcp import FastMCP

#server name
mcp=FastMCP("Math")

# server tool
@mcp.tool()
def add(a:int,b:int)->int:
    """_summary_
    Add to numbers
    """
    return a+b

# 2nd tool [any no. of tools can be formed]
@mcp.tool()
def multiple(a:int,b:int)-> int:
    """Multiply two numbers"""
    return a*b

# transport : comm. mechanism btw server and client
#The transport="stdio" argument tells the server to:
# Use standard input/output (stdin 
# and stdout) to receive and respond to tool function calls.
if __name__=="__main__":
    mcp.run(transport="stdio") # command line se hi[local]