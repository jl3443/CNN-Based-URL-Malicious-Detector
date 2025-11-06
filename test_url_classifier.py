#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tensorflow as tf
import numpy as np
import pickle
import os
from utils import *

def test_imports():
    """测试所有必要的导入"""
    try:
        print("✅ TensorFlow version:", tf.__version__)
        print("✅ NumPy version:", np.__version__)
        print("✅ All imports successful!")
        return True
    except Exception as e:
        print("❌ Import error:", e)
        return False

def test_model_loading():
    """测试模型加载"""
    try:
        checkpoint_path = "./checkpoints/model-81000"
        
        # 检查模型文件是否存在
        if not os.path.exists(checkpoint_path + ".meta"):
            print("❌ Model files not found at:", checkpoint_path)
            return False
            
        print("✅ Model files found")
        
        # 尝试加载模型
        graph = tf.Graph()
        with graph.as_default():
            session_conf = tf.compat.v1.ConfigProto(allow_soft_placement=True)
            sess = tf.compat.v1.Session(config=session_conf)
            with sess.as_default():
                saver = tf.compat.v1.train.import_meta_graph(checkpoint_path + ".meta")
                saver.restore(sess, checkpoint_path)
                print("✅ Model loaded successfully")
                return True
                
    except Exception as e:
        print("❌ Model loading error:", e)
        return False

def test_dictionary_loading():
    """测试字典加载"""
    try:
        dict_path = "./dictionaries/full_dataset_bs256chars_dict.p"
        if os.path.exists(dict_path):
            with open(dict_path, 'rb') as f:
                char_dict = pickle.load(f)
            print("✅ Character dictionary loaded, size:", len(char_dict))
            return True
        else:
            print("❌ Dictionary file not found:", dict_path)
            return False
    except Exception as e:
        print("❌ Dictionary loading error:", e)
        return False

def main():
    print("=== URL Classifier Environment Test ===\n")
    
    # 测试导入
    print("1. Testing imports...")
    if not test_imports():
        return
    
    print("\n2. Testing dictionary loading...")
    if not test_dictionary_loading():
        return
    
    print("\n3. Testing model loading...")
    if not test_model_loading():
        return
    
    print("\n🎉 All tests passed! Your URL classifier environment is ready.")
    print("\nYou can now run your URLNet_Test_Interface.ipynb in Jupyter Notebook.")

if __name__ == "__main__":
    main() 