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

parser = argparse.ArgumentParser(description="My simple git for training")
subparsers = parser.add_subparsers(title="Commands", dest="command")

parser_add = subparsers.add_parser('add', help="add files")
parser_add.add_argument("filename", help="write filenames")

parser_cat_file = subparsers.add_parser("cat-file", help="cat files")
parser_cat_file.add_argument("filename", help="write filenames")

parser_check_ignore = subparsers.add_parser("check-ignore", help="check-ignore")
parser_check_ignore.add_argument("filename", help="check-ignore filenames")                                            

parser_checkout = subparsers.add_parser("checkout", help="checkout")
parser_checkout.add_argument("filename", help="checkout filenames")

parser_commit = subparsers.add_parser("commit", help="commit")
parser_commit.add_argument("filename", help="commit filenames")

parser_hash_object = subparsers.add_parser("hash-object", help="hash-object")
parser_hash_object.add_argument("filename", help="hash-object filenames")

parser_init = subparsers.add_parser("init", help="init")
parser_init.add_argument("filename", help="init filenames")

parser_log = subparsers.add_parser("log", help="log")
parser_log.add_argument("filename", help="log filenames")

parser_ls_files = subparsers.add_parser("ls-files", help="ls-files")
parser_ls_files.add_argument("filename", help="ls-files filenames")

parser_ls_tree = subparsers.add_parser("ls-tree", help="ls-tree")
parser_ls_tree.add_argument("filename", help="ls-tree filenames")

parser_rev_parse = subparsers.add_parser("rev-parse", help="rev-parse")
parser_rev_parse.add_argument("filename", help="rev-parse filenames")

parser_rm = subparsers.add_parser("rm", help="rm")
parser_rm.add_argument("filename", help="rm filenames")

parser_show_ref = subparsers.add_parser("show-ref", help="show-ref")
parser_show_ref.add_argument("filename", help="show-ref filenames")

parser_status = subparsers.add_parser("status", help="status")
parser_status.add_argument("filename", help="status filenames")

parser_tag = subparsers.add_parser("tag", help="tag")
parser_tag.add_argument("filename", help="tag filenames")

def main():
    args = parser.parse_args()
    match args.command:
        case "add"          : cmd_add(args)
        case "cat-file"     : cmd_cat_file(args)
        case "check-ignore" : cmd_check_ignore(args)
        case "checkout"     : cmd_checkout(args)
        case "commit"       : cmd_commit(args)
        case "hash-object"  : cmd_hash_object(args)
        case "init"         : cmd_init(args)
        case "log"          : cmd_log(args)
        case "ls-files"     : cmd_ls_files(args)
        case "ls-tree"      : cmd_ls_tree(args)
        case "rev-parse"    : cmd_rev_parse(args)
        case "rm"           : cmd_rm(args)
        case "show-ref"     : cmd_show_ref(args)
        case "status"       : cmd_status(args)
        case "tag"          : cmd_tag(args)
        case _              : print("Bad command.")

def cmd_add(args):
    return "cmd_add"

def cmd_cat_file(args):
    return "cmd_cat_file"

def cmd_check_ignore(args):
    return "cmd_check_ignore"

def cmd_checkout(args):
    return "cmd_checkout"

def cmd_commit(args):
    return "cmd_commit"

def cmd_hash_object(args):
    return "cmd_hash_object"

def cmd_init(args):
    return "cmd_init"

def cmd_log(args):
    return "cmd_log"

def cmd_ls_files(args):
    return "cmd_ls_files"

def cmd_ls_tree(args):
    return "cmd_ls_tree"

def cmd_rev_parse(args):
    return "cmd_rev_parse"

def cmd_rm(args):
    return "cmd_rm"

def cmd_show_ref(args):
    return "cmd_show_ref"

def cmd_status(args):
    return "cmd_status"

def cmd_tag(args):
    return "cmd_tag"

