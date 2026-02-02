# -*- coding: utf-8 -*-
# ---------------------------------------------------------------
# Assignment3Script.py
# Created on: 2021-08-20
# Description: This script is the process for doing a weighted
# overlay where weights will change based on paired values.
# ---------------------------------------------------------------

# Import arcpy module, this adds all of the ArcGIS functions to
# Python, they are not included by default. ArcGIS must be installed
# on the computer you use this script with.
import arcpy

# We need to make sure we have the Spatial Analyst Extension Checked
arcpy.CheckOutExtension("3D")
arcpy.CheckOutExtension("spatial")
arcpy.CheckOutExtension("ImageAnalyst")

# To allow overwriting outputs, change overwriteOutput option to True.
arcpy.env.overwriteOutput = True


# VARIABLES

# First we will define our existing raster files
# Note: We will save the path to the files as a variable so we
# Only need to enter this information once, and we will concatenate
# Additonal strings to create variables with the names
# This path value needs to be changed according to your local path settings!!!
path = r"C:\Users\yilan\OneDrive\Documents\GGR321 !!!\GGR321 A3 Yilan Hong 1010259480\Data\Part1\\"

# The location of the trailhead
TrailHead = path + "TrailHead.shp"

# Your selected best sightseeing location in the last step as the destination
# You need to change the file name from "CandidateSpot_X" to the name of the best sightseeing location
# CandidateSpot_A? CandidateSpot_B? CandidateSpot_C?
Destination = path + "CandidateSpot_C.shp"

# The Slope Cost Raster that you created
# You may need to change the file name
# If it is inside a folder, then you need to include the folder e.g.
# "foldername\\filename.tif"
SlopeCost = path + "SlopeCost.tif"

# The Land Use Cost Raster that you created
# You may need to change the file name
LandCost = path + "LandCost.tif"

out_folder = path

# PROCESS

# Instead of Weighted Overlay, this approach multiplies each
# raster by a weight (the weight of both rasters equals 1)
# and then adds the two weighted rasters together.

# Process: Times for Slope
# Used to multiple the slope cost by the weight
# In your code, the 0.5 will need to be changed to a variable
# tSLC_tif = arcpy.sa.Times(0.5, SlopeCost)

# Process: Times for land use
# Used to multiple the land use cost by the weight
# tLCC_tif = arcpy.sa.Times(0.5, LandCost)

# Process: Plus
# Used to add the two weighted costs together for the cost surface
# Cost_tif = arcpy.sa.Plus(tSLC_tif, tLCC_tif)

# Process: Least Cost Path (intelligence)
# Use to calculate the least-cost path between the trailhead and your chosen candidate location
# LeastCostPath = arcpy.intelligence.LeastCostPath(Cost_tif, TrailHead, Destination, LeastPath)



# CREATE A DICTIONARY OF SLOPE/LANDUSE WEIGHT PAIRS

# A dictionary can be used to store a 'key' that can be used to store one or more 'values'.
# A simple dictionary will look like the following:
# dictionary = {'key': 'value',
#               'key_2': 'value_2'}
# In order to print 'value_2', you would use the following code:
# print(dict_ex['key_2'])

# Next, we can use a nested dictionary in order to iterate through it using a for loop. We
# can also store multiple 'key':'value' pairs within each nest.
# Here's an example of a nested dictionary:
# dict_ex2 = {'employee_1': {'name': 'Aisha', 'age': 32, 'skill': 'programming'},
#             'employee_2': {'name': 'Malik', 'age': 24, 'skill': 'writing'},
#             'employee_3': {'name': 'Una', 'age': 27, 'skill': 'statistics'}}
# In order to retrieve the 'age' of 'employee_2', you would use the following code:
# print(dict_ex2['employee_2']['age'])

# FORMAT FUNCTION AND THE {} PLACEHOLDER
# In python, we can use the format function to add a value or object into a string.
# When using a for loop, you will be creating multiple outputs that will need to be
# named differently so they do not overwrite each other.
# For example:
# for i in range(1,4):
#     print("The current number is {}".format(i))
# This for loop will output:
# The current number is 1
# The current number is 2
# The current number is 3
# By using the format function, we can inject the value of i into the printed string
# by using {} as a placeholder.


# CREATE YOUR DICTIONARY HERE
weights = {
    1: {"slope": 0.90, "land": 0.10},
    2: {"slope": 0.75, "land": 0.25},
    3: {"slope": 0.65, "land": 0.35},
    4: {"slope": 0.55, "land": 0.45},
    5: {"slope": 0.45, "land": 0.55},
    6: {"slope": 0.35, "land": 0.65},
    7: {"slope": 0.25, "land": 0.75},
    8: {"slope": 0.10, "land": 0.90}
}

# CREATE YOUR FOR LOOP ARCPY SCRIPT HERE
for i in range(1, 9):
    try:
        w_land = weights[i]['slope']
        w_slope = weights[i]['land']

        #Keep track of which iteration is running
        arcpy.AddMessage("Running pair {}: slope {} land {}".format(i, w_slope, w_land))

        #Making raster objects
        slope_r = arcpy.Raster(SlopeCost)
        land_r = arcpy.Raster(LandCost)

        #Multiply rasters by weights
        weighted_slope = arcpy.sa.Times(w_slope, slope_r)
        weighted_land  = arcpy.sa.Times(w_land, land_r)

        #Add together to create cost surface
        cost_surface = arcpy.sa.Plus(weighted_slope, weighted_land)

        #Saving cost surface rasters
        cost_out = out_folder + "CostSurface_pair{}.tif".format(i)
        cost_surface.save(cost_out)

        #Confirm cost surface was saved
        arcpy.AddMessage("Saved cost surface: {}".format(cost_out))

        #Processing message
        arcpy.AddMessage("Computing least cost path. . .")
        #Least cost path
        leastpath_out = out_folder + "LeastPath_pair{}.shp".format(i)
        arcpy.intelligence.LeastCostPath(cost_surface, TrailHead, Destination, leastpath_out)
        #Confirm least cost path is saved
        arcpy.AddMessage("Saved least cost path: {}".format(leastpath_out))


    except Exception as e:
        arcpy.AddError("Error occurred: {}".format(e))
        continue

arcpy.AddMessage("Script completed!")
