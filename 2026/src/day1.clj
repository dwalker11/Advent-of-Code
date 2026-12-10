(require '[clojure.string :as str])

(def input
  (str/split (slurp "input/day1.txt") #"\n"))

(defn build-hash
  []
  (reduce
   (fn [accum x]
     (if (contains? accum x)
       (update accum x inc)
       (assoc accum x 1)))
   {}
   input))

(defn main
  []
  (let [result (build-hash)]
    (->>
     result
     (sort-by val >)
     (take 3)
     (keys)
     (map parse-long)
     (apply *))))

(println (main))
