#!/bin/sh
set -eu

exec claude mcp add --transport http --scope user pivlu https://pivlu.com/mcp
