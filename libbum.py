import argparse
import configparser
import grp, pwd
import hashlib
import os
import re
import sys
import zlib

from math import ceil
from fnmatch import fnmatch
from datetime import datetime, timezone

argparser = argparse.ArgumentParser(description="My simple git for training")
argsubparsers = argparser.add_subparsers(title="Commands", dest="command")

def main(argv=sys.argv[1:]):
    args = argparser.parse_args(argv)
    match args.command:
        case "add"          : print("cmd_add(args)")
        case "cat-file"     : print("cmd_cat_file(args)")
        case "check-ignore" : print("cmd_check_ignore(args)")
        case "checkout"     : print("cmd_checkout(args)")
        case "commit"       : print("cmd_commit(args)")
        case "hash-object"  : print("cmd_hash_object(args)")
        case "init"         : print("cmd_init(args)")
        case "log"          : print("cmd_log(args)")
        case "ls-files"     : print("cmd_ls_files(args)")
        case "ls-tree"      : print("cmd_ls_tree(args)")
        case "rev-parse"    : print("cmd_rev_parse(args)")
        case "rm"           : print("cmd_rm(args)")
        case "show-ref"     : print("cmd_show_ref(args)")
        case "status"       : print("cmd_status(args)")
        case "tag"          : print("cmd_tag(args)")
        case _              : print("Bad command.")
