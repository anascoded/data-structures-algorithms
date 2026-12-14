# Problem 1
for f in problem1_res/*.txt; do echo "=== $f ==="; python3 ski.py < "$f"; done

# Problem 2
for i in {1..12}; do echo "=== flood_$i ==="; python3 flood.py < problem2_res/flood_${i}.txt; done

# Problem 3
for i in {1..8}; do echo "=== park_input$i ==="; python3 park.py < problem3_res/park_input${i}.txt; done
