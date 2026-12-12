(ns day1.solution
  (:require [clojure.java.io :as io]
            [clojure.string :as str]))

(def input
  (str/split (slurp (io/resource "day1/input.txt")) #"\n"))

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
