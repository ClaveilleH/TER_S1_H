
```
curl --request GET \          
     --url 'https://pacmaze-s1-h.onrender.com/sum?width=23&height=30' \
     --header 'Accept: application/json' \
     --header 'Authorization: Bearer {{rnd_6zV8rHEBBzA0CnvS4vfajmSmzemG}}'
```

```
curl --request GET \          
     --url 'https://pacmaze-s1-h.onrender.com/sum?width=23&height=30&house_width=3&house_height=3' \                      
     --header 'Accept: application/json' \                                
     --header 'Authorization: Bearer {{rnd_6zV8rHEBBzA0CnvS4vfajmSmzemG}}'
```


```
curl --request GET \
     --url 'https://pacmaze-s1-h.onrender.com/sum?width=28&height=31&house_width=4&house_height=3&zone_width=2&zone_height=2&alignement=vertical&nb_zones=4' \
     --header 'Accept: application/json' \
     --header 'Authorization: Bearer {{rnd_6zV8rHEBBzA0CnvS4vfajmSmzemG}}'
```

```
curl --request GET \
     --url 'https://pacmaze-s1-h.onrender.com/sum?width=23&height=30' \
     --header 'Accept: application/json' \
     --header 'Authorization: Bearer rnd_6zV8rHEBBzA0CnvS4vfajmSmzemG' \
     -s \
     > maze.json
```