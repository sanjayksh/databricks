# Databricks notebook source
spark.range(10000000).write.mode("overwrite").saveAsTable("test")
