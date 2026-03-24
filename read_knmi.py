import xarray as xr

file_path = 'KMDS__OPER_P___10M_OBS_L2_202603240830.nc'  # the file you downloaded

ds = xr.open_dataset(file_path)

print(ds)
print(ds.data_vars)

df = ds.to_dataframe().reset_index()
df = df[[
    "stationname", "time",
    "ta", "ff", "fx", "dd",
    "rh", "pp", "p0", "rg"
]] # add others

print(df)