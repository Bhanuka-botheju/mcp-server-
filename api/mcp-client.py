from contextlib import AsyncExitStack
import traceback
from typing import Optional
from venv import logger
from anthropic import Anthropic
from mcp import ClientSession, StdioServerParameters, stdio_client


class MCPClient:
    def __init__(self):
        self.session: Optional[ClientSession] = None
        self.exit_stack = AsyncExitStack()
        self.llm = Anthropic()
        self.tools = []
        self.messages =[]
        self.logger = logger

    # CONNECT TO THE MCP SERVER
    async def connet_to_server(self , server_script_path:str):
        try:
            is_python = server_script_path.endswith(".py")
            is_js = server_script_path.endswith(".js")
            if not (is_python or is_js):
                raise ValueError("Server script must be a .py or .js file")
            
            command = "python" if is_python else "node"
            server_params = StdioServerParameters(
                command=command , args=[server_script_path],env=None
            )

            stdio_transport = await self.exit_stack.enter_async_context(
                stdio_client(server_params)
            )

            self.stdio , self.write = stdio_transport
            self.session = await self.exit_stack.enter_async_context(
                ClientSession(self.stdion , self.write)
            )

            await self.session.initialize()

            mcp_tools = await self.get_mcp_tools()

            self.logger.info("Connected to MCP server")
            self.tools = [{
                "name": tool.name,
                "description": tool.description,
                "input_schema": tool.inputschema,
            }
            for tool in mcp_tools
            ]

            self.logger.info(f"Available tools: {self.tools}")

           

        except Exception as e:
            self.logger.error(f"Error connecting to mcp_server:{e}")
            traceback.print_exe()
            raise

    # CALL A MCP TOOL

    # GET MCP TOOLS LIST

    # PROCESS QUERY 

    # CALL LLM

    # cleanup

    ## log converstation